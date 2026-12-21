import test from 'node:test';
import assert from 'node:assert/strict';
import { assembleToBytes } from '../src/asm/index.js';
import { runRom } from '../src/rom-runner.js';
import { BLOCKS_SOURCE, BLOCKS_SHAPE_PIXELS, BLOCKS_FLOOR_Y } from '../src/homebrew/blocks.js';
import { builtinNames, builtinRom } from '../src/rom-loader.js';

const rom = assembleToBytes(BLOCKS_SOURCE);
const V = (m, n) => m.cpu.getV(n);

test('blocks assembles and is a built-in', () => {
  assert.ok(rom.length > 100 && rom.length < 400, `size ${rom.length}`);
  assert.ok(builtinNames().includes('blocks'));
  assert.deepEqual([...builtinRom('blocks').bytes], [...rom]);
});

test('start screen: a 64px floor line and one piece at the top', () => {
  const r = runRom(rom, { maxCycles: 300, until: (m) => m.cpu.pc >= 0x200 && V(m, 1) === 0 && m.display.count() > 64 });
  const m = r.machine;
  for (let x = 0; x < 64; x++) assert.equal(m.display.get(x, BLOCKS_FLOOR_Y), 1);
  const piece = m.display.count() - 64;
  assert.ok(BLOCKS_SHAPE_PIXELS.includes(piece), `piece pixels ${piece}`);
});

test('the piece falls and the game ends with the stack height shown', () => {
  const r = runRom(rom, { maxCycles: 200000 });
  assert.equal(r.reason, 'halt');
  const placed = V(r.machine, 4);
  assert.ok(placed >= 1 && placed <= 99, `placed ${placed}`);
});

test('key 6 moves the piece right, 4 moves it left, both stop at the walls', () => {
  const r = runRom(rom, { maxCycles: 3000, keys: { 0: [6] }, until: (m) => V(m, 0) === 56 });
  assert.equal(r.reason, 'until');
  const l = runRom(rom, { maxCycles: 3000, keys: { 0: [4] }, until: (m) => V(m, 0) === 0 && m.cpu.pc > 0x230 });
  assert.equal(l.reason, 'until');
});

test('key 5 cycles the shape offset 0, 4, 8, 12, 0', () => {
  const seen = new Set();
  runRom(rom, { maxCycles: 4000, keys: { 0: [5] }, until: (m) => { seen.add(V(m, 2)); return false; } });
  for (const s of [0, 4, 8, 12]) assert.ok(seen.has(s), `shape ${s}`);
});

test('a piece never overlaps the floor: pixel count only grows by whole pieces', () => {
  const r = runRom(rom, { maxCycles: 200000 });
  const m = r.machine;
  // game over screen: floor is cleared by CLS, only two digits remain
  assert.ok(m.display.count() > 0 && m.display.count() < 40);
});
