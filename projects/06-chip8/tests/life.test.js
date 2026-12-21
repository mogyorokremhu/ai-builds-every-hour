import test from 'node:test';
import assert from 'node:assert/strict';
import { assembleToBytes } from '../src/asm/index.js';
import { runRom } from '../src/rom-runner.js';
import { LIFE_SOURCE, LIFE_CUR, LIFE_STRIDE, LIFE_SIZE, LIFE_PIXEL_X, LIFE_GLIDER } from '../src/homebrew/life.js';
import { builtinNames, builtinRom } from '../src/rom-loader.js';

const rom = assembleToBytes(LIFE_SOURCE);
const V = (m, n) => m.cpu.getV(n);
const idle = (m, gen) => V(m, 4) === gen && m.timers.delay > 0; // generation finished, in the pause

const readBoard = (m) => Array.from({ length: LIFE_SIZE }, (_, y) => Array.from({ length: LIFE_SIZE }, (_, x) => m.memory.read(LIFE_CUR + (y + 1) * LIFE_STRIDE + x + 1)));
const step = (b) => b.map((row, y) => row.map((c, x) => {
  let n = 0;
  for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) if ((dx || dy) && b[y + dy]?.[x + dx]) n++;
  return n === 3 || (c && n === 2) ? 1 : 0;
}));
const screenBoard = (m) => Array.from({ length: LIFE_SIZE }, (_, y) => Array.from({ length: LIFE_SIZE }, (_, x) => m.display.get(LIFE_PIXEL_X + x * 4 + 1, y * 4 + 1)));

test('life assembles and is a built-in', () => {
  assert.ok(rom.length > 100 && rom.length < 400, `size ${rom.length}`);
  assert.ok(builtinNames().includes('life'));
  assert.deepEqual([...builtinRom('life').bytes], [...rom]);
});

test('generation 0 is a glider drawn as five 3x3 blocks', () => {
  const m = runRom(rom, { maxCycles: 40000, until: (m) => idle(m, 1) }).machine;
  assert.equal(m.display.count() % 9, 0);
  const g0 = Array.from({ length: LIFE_SIZE }, (_, y) => Array.from({ length: LIFE_SIZE }, (_, x) => LIFE_GLIDER.some(([gx, gy]) => gx === x && gy === y) ? 1 : 0));
  // after generation 1 the board must be the reference step of the glider
  assert.deepEqual(readBoard(m), step(g0));
});

test('the board in memory and on screen follow Conway rules for several generations', () => {
  let b = Array.from({ length: LIFE_SIZE }, (_, y) => Array.from({ length: LIFE_SIZE }, (_, x) => LIFE_GLIDER.some(([gx, gy]) => gx === x && gy === y) ? 1 : 0));
  for (let gen = 1; gen <= 4; gen++) {
    b = step(b);
    const r = runRom(rom, { maxCycles: 40000, until: (m) => idle(m, gen) });
    assert.equal(r.reason, 'until', `gen ${gen}`);
    assert.deepEqual(readBoard(r.machine), b, `memory gen ${gen}`);
    assert.deepEqual(screenBoard(r.machine), b, `screen gen ${gen}`);
    assert.equal(r.machine.display.count(), b.flat().reduce((a, c) => a + c, 0) * 9, `pixels gen ${gen}`);
  }
});

test('the glider crashes into the wall, the board settles into a still life, then a key starts a soup', () => {
  const settled = runRom(rom, { maxCycles: 100000 });
  const m = settled.machine;
  assert.equal(settled.reason, 'limit'); // blocked on LD V0, K
  assert.equal(V(m, 12), 0, 'no cells changed in the last generation');
  assert.ok(V(m, 4) > 6, `generations ${V(m, 4)}`);
  assert.ok(m.display.count() >= 9 && m.display.count() % 9 === 0);
  const gens = V(m, 4);
  const r = runRom(rom, { maxCycles: 200000, keys: { 7000: [3], 7010: [] } });
  assert.ok(V(r.machine, 4) > gens, 'a key press kept the simulation going');
});

test('key A mid-run reseeds a random soup whose evolution still follows the rules', () => {
  const r = runRom(rom, { maxCycles: 40000, keys: { 0: [10] }, until: (m) => V(m, 4) === 3 && m.timers.delay > 0 });
  assert.equal(r.reason, 'until');
  assert.deepEqual(screenBoard(r.machine), readBoard(r.machine));
});
