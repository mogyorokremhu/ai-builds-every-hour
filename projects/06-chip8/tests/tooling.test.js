// Cross-module tests for the Phase 10 tooling: save states, rewind, export, ROM database, benchmark.
import test from 'node:test';
import assert from 'node:assert/strict';
import { seededRng } from '../src/ops/random.js';
import { Machine } from '../src/machine.js';
import { builtinRom, builtinNames } from '../src/rom-loader.js';
import { saveState, loadState, stringifyState, parseState } from '../src/savestate.js';
import { RewindBuffer } from '../src/rewind.js';
import { toPNG, toGIF, recordGIF } from '../src/export.js';
import { identify, recommendedQuirks } from '../src/rom-db.js';
import { benchmarkRom, formatIps } from '../src/benchmark.js';

const boot = (name) => {
  const m = new Machine();
  m.loadRom(builtinRom(name).bytes);
  return m;
};
const snapshot = (m) => JSON.stringify(saveState(m));

test('every built-in ROM survives a JSON save/load round trip mid-run', () => {
  for (const name of builtinNames()) {
    const a = boot(name);
    a.run(700);
    const b = new Machine();
    loadState(b, parseState(stringifyState(a)));
    assert.equal(snapshot(b), snapshot(a), name);
    // the PRNG closure is not part of a save state, so give both machines the same fresh stream
    a.rng = seededRng(7);
    b.rng = seededRng(7);
    a.run(300);
    b.run(300);
    assert.equal(snapshot(b), snapshot(a), `${name} diverged after restore`);
  }
});

test('rewind then replay reproduces the same future', () => {
  const m = boot('bounce');
  const rb = new RewindBuffer({ capacity: 10, interval: 100 });
  rb.run(m, 600);
  const future = (() => { const c = new Machine(); loadState(c, saveState(m)); c.run(200); return snapshot(c); })();
  assert.ok(rb.rewind(m));
  assert.ok(rb.rewind(m));
  const target = m.cycles;
  m.run(600 - target + 200);
  assert.equal(snapshot(m), future);
});

test('save states can feed the exporters', () => {
  const m = boot('pong');
  m.run(2000);
  const copy = new Machine();
  loadState(copy, parseState(stringifyState(m)));
  const png = toPNG(copy.display.pixels, { scale: 2 });
  assert.deepEqual([...png.slice(0, 8)], [137, 80, 78, 71, 13, 10, 26, 10]);
  const gif = recordGIF(copy, { frames: 3, every: 50 });
  assert.equal(String.fromCharCode(...gif.slice(0, 6)), 'GIF89a');
  assert.equal(gif[gif.length - 1], 0x3b);
});

test('recordGIF is deterministic for identical machines', () => {
  const a = recordGIF(boot('snake'), { frames: 4, every: 80 });
  const b = recordGIF(boot('snake'), { frames: 4, every: 80 });
  assert.deepEqual(a, b);
  const frames = [new Uint8Array(64 * 32), new Uint8Array(64 * 32).fill(1)];
  assert.ok(toGIF(frames).length > 20);
});

test('database identifies ROMs and its quirks produce a runnable machine', () => {
  for (const name of builtinNames()) {
    const rom = builtinRom(name).bytes;
    assert.equal(identify(rom).name, name);
    const m = new Machine({ quirks: recommendedQuirks(rom) });
    m.loadRom(rom);
    m.run(200);
    assert.ok(m.cycles >= 200, name);
  }
});

test('benchmark uses an injected clock deterministically', () => {
  let t = 0;
  const res = benchmarkRom(builtinRom('bounce').bytes, { cycles: 1000, rounds: 3, now: () => (t += 10) });
  assert.equal(res.samples.length, 3);
  assert.equal(res.min, res.max);
  assert.equal(res.median, res.min);
  assert.equal(formatIps(res.median), formatIps(1000 / 0.01));
});
