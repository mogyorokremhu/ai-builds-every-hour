import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { sha, GOLDEN_CYCLES } from '../scripts/rom-build.js';
import { builtinRom } from '../src/rom-loader.js';
import { runRom } from '../src/rom-runner.js';
import { renderAscii } from '../src/ascii.js';

const committed = JSON.parse(readFileSync(new URL('../roms/manifest.json', import.meta.url), 'utf8'));

// Independent golden snapshots for the Phase 17 homebrew ROMs: lit-pixel count, first/last lit row,
// and frame hashes at two earlier checkpoints, so a drift is easy to localise in time.
const GOLDEN = {
  breakout: { pixels: 22, rows: [13, 17], at: { 500: '42126d72d28d3f57', 1500: '10052375e061d6b2' } },
  blocks: { pixels: 64, rows: [31, 31], at: { 500: '1434c252e3fac8fe', 1500: '823ca1c182aadc83' } },
  maze: { pixels: 512, rows: [0, 31], at: { 500: 'c32ad6942679359c', 1500: 'ab2ef53afa8d27a0' } },
  life: { pixels: 45, rows: [4, 14], at: { 500: 'ff263ae16e339e94', 1500: 'a802612fd23ceb6e' } },
  tune: { pixels: 135, rows: [14, 30], at: { 500: '447aa7a51c221f57', 1500: 'c0c6af7b63b57451' } },
};

const frameAt = (name, cycles) => {
  const { machine } = runRom(builtinRom(name).bytes, { maxCycles: cycles });
  return renderAscii(machine.display, { style: 'hash' });
};
const litRows = (frame) => frame.split('\n').flatMap((r, i) => (r.includes('#') ? [i] : []));
const pixels = (frame) => [...frame].filter((c) => c === '#').length;

for (const [name, g] of Object.entries(GOLDEN)) {
  test(`${name}: golden frame at ${GOLDEN_CYCLES} cycles has the expected shape`, () => {
    const frame = frameAt(name, GOLDEN_CYCLES);
    const rows = litRows(frame);
    assert.equal(pixels(frame), g.pixels);
    assert.deepEqual([rows[0], rows.at(-1)], g.rows);
    assert.equal(sha(frame), committed[name].frame);
  });
  for (const [cycles, hash] of Object.entries(g.at)) {
    test(`${name}: frame after ${cycles} cycles is stable`, () => {
      assert.equal(sha(frameAt(name, Number(cycles))), hash);
    });
  }
}

test('golden frames of the five new ROMs are all different', () => {
  const hashes = Object.keys(GOLDEN).map((n) => committed[n].frame);
  assert.equal(new Set(hashes).size, hashes.length);
});

test('running the same ROM twice gives identical frames (seeded RNG)', () => {
  for (const name of Object.keys(GOLDEN)) assert.equal(frameAt(name, 800), frameAt(name, 800));
});
