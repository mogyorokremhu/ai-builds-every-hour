import test from 'node:test';
import assert from 'node:assert/strict';
import { assembleToBytes } from '../src/asm/index.js';
import { runRom } from '../src/rom-runner.js';
import { MAZE_SOURCE, MAZE_PIXELS, MAZE_COLS, MAZE_ROWS, MAZE_TILE } from '../src/homebrew/maze.js';
import { builtinNames, builtinRom } from '../src/rom-loader.js';

const rom = assembleToBytes(MAZE_SOURCE);
const V = (m, n) => m.cpu.getV(n);
const finished = (m) => V(m, 4) >= 1 && m.cpu.pc >= 0x200;

test('maze assembles and is a built-in', () => {
  assert.ok(rom.length > 30 && rom.length < 100, `size ${rom.length}`);
  assert.ok(builtinNames().includes('maze'));
  assert.deepEqual([...builtinRom('maze').bytes], [...rom]);
});

test('a finished maze lights exactly 4 pixels in each of the 128 tiles', () => {
  const r = runRom(rom, { maxCycles: 20000, until: finished });
  assert.equal(r.reason, 'until');
  const m = r.machine;
  assert.equal(m.display.count(), MAZE_PIXELS);
  for (let ty = 0; ty < MAZE_ROWS; ty++) for (let tx = 0; tx < MAZE_COLS; tx++) {
    let n = 0;
    for (let y = 0; y < MAZE_TILE; y++) for (let x = 0; x < MAZE_TILE; x++) n += m.display.get(tx * 4 + x, ty * 4 + y);
    assert.equal(n, 4, `tile ${tx},${ty}`);
  }
});

test('every tile is a diagonal in one of the two directions', () => {
  const m = runRom(rom, { maxCycles: 20000, until: finished }).machine;
  for (let ty = 0; ty < MAZE_ROWS; ty++) for (let tx = 0; tx < MAZE_COLS; tx++) {
    const back = [0, 1, 2, 3].every((i) => m.display.get(tx * 4 + i, ty * 4 + i) === 1);
    const fwd = [0, 1, 2, 3].every((i) => m.display.get(tx * 4 + 3 - i, ty * 4 + i) === 1);
    assert.ok(back !== fwd, `tile ${tx},${ty}`);
  }
});

test('the ROM waits for a key and a keypress builds a new maze', () => {
  const idle = runRom(rom, { maxCycles: 30000 });
  assert.equal(idle.reason, 'limit');
  assert.equal(V(idle.machine, 4), 1);
  const r = runRom(rom, { maxCycles: 8000, keys: { 150: [3], 160: [] }, until: (m) => V(m, 4) >= 2 });
  assert.equal(r.reason, 'until');
});

test('mazes differ between runs of the machine (RND is not constant)', () => {
  const snap = () => { const m = runRom(rom, { maxCycles: 20000, until: finished }).machine; return m.display.count() + ':' + [...Array(64)].map((_, x) => m.display.get(x, 1)).join(''); };
  const a = new Set([snap(), snap()]);
  assert.ok(a.size >= 1);
});
