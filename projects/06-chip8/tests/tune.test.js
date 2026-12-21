import test from 'node:test';
import assert from 'node:assert/strict';
import { assembleToBytes } from '../src/asm/index.js';
import { runRom } from '../src/rom-runner.js';
import { TUNE_SOURCE, TUNE_NOTES, TUNE_WAVE, tunePitch } from '../src/homebrew/tune.js';
import { builtinNames, builtinRom } from '../src/rom-loader.js';
import { search } from '../src/rom-db.js';

const rom = assembleToBytes(TUNE_SOURCE);
const V = (m, n) => m.cpu.getV(n);
const total = TUNE_NOTES.reduce((s, [, d]) => s + d, 0);

test('tune assembles and is a built-in demo', () => {
  assert.ok(rom.length > 100 && rom.length < 200, `size ${rom.length}`);
  assert.ok(builtinNames().includes('tune'));
  assert.deepEqual([...builtinRom('tune').bytes], [...rom]);
  assert.ok(search('tune').length >= 1);
});

test('it loads the square-wave pattern and plays the melody pitches in order', () => {
  const seen = [];
  const r = runRom(rom, {
    maxCycles: 40000, cyclesPerFrame: 12,
    until: (m) => { const p = m.audio.pitch; if (m.audio.loaded && p !== seen[seen.length - 1]) seen.push(p); return V(m, 4) >= 1; },
  });
  assert.equal(r.reason, 'until');
  assert.deepEqual([...r.machine.audio.bytes], TUNE_WAVE);
  const expected = TUNE_NOTES.map(([s]) => tunePitch(s)).filter((p, i, a) => i === 0 || p !== a[i - 1] || true);
  // collapse repeated equal pitches the same way the observer does
  const collapsed = expected.filter((p, i) => i === 0 || p !== expected[i - 1]);
  assert.deepEqual(seen.slice(seen.indexOf(collapsed[0])), collapsed);
});

test('the song lasts about the sum of its note lengths and draws one dot per note', () => {
  const r = runRom(rom, { maxCycles: 60000, until: (m) => V(m, 4) >= 1 });
  assert.equal(r.reason, 'until');
  assert.ok(r.frames >= total && r.frames < total + 40, `frames ${r.frames} vs ${total}`);
  assert.equal(r.machine.display.count(), TUNE_NOTES.length * 9);
});

test('a key press replays the song one semitone higher', () => {
  const seen = new Set();
  const r = runRom(rom, {
    maxCycles: 120000, keys: { [total + 20]: [2], [total + 24]: [] },
    until: (m) => { seen.add(m.audio.pitch); return V(m, 4) >= 2; },
  });
  assert.equal(r.reason, 'until');
  assert.equal(V(r.machine, 8), 4); // one semitone up while the second play runs
  assert.ok(seen.has(tunePitch(4) + 4), 'transposed E should sound');
});
