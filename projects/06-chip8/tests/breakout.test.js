import test from 'node:test';
import assert from 'node:assert/strict';
import { assembleToBytes } from '../src/asm/index.js';
import { runRom } from '../src/rom-runner.js';
import { BREAKOUT_SOURCE, BREAKOUT_BRICKS, BREAKOUT_PADDLE_Y, BREAKOUT_PADDLE_START } from '../src/homebrew/breakout.js';
import { builtinNames, builtinRom } from '../src/rom-loader.js';

const rom = assembleToBytes(BREAKOUT_SOURCE);
const V = (m, n) => m.cpu.getV(n);

test('breakout assembles and is a built-in', () => {
  assert.ok(rom.length > 100 && rom.length < 500, `size ${rom.length}`);
  assert.ok(builtinNames().includes('breakout'));
  assert.deepEqual([...builtinRom('breakout').bytes], [...rom]);
});

test('start screen: 24 bricks of 6x2 pixels, an 8px paddle and one ball', () => {
  const r = runRom(rom, { maxCycles: 400 });
  const d = r.machine.display;
  assert.equal(d.count(), BREAKOUT_BRICKS * 12 + 8 + 1);
  for (let x = BREAKOUT_PADDLE_START; x < BREAKOUT_PADDLE_START + 8; x++) assert.equal(d.get(x, BREAKOUT_PADDLE_Y), 1);
});

test('keys 4 and 6 move the paddle and it stops at the walls', () => {
  const l = runRom(rom, { maxCycles: 3000, keys: { 0: [4] }, until: (m) => V(m, 4) === 0 });
  assert.equal(l.reason, 'until');
  const r = runRom(rom, { maxCycles: 3000, keys: { 0: [6] }, until: (m) => V(m, 4) === 56 });
  assert.equal(r.reason, 'until');
});

test('an unattended ball eventually ends the game, showing the bricks broken', () => {
  const r = runRom(rom, { maxCycles: 60000 });
  assert.equal(r.reason, 'halt');
  assert.ok(V(r.machine, 0xa) <= BREAKOUT_BRICKS);
  assert.equal(V(r.machine, 0xb), 0);
});

test('breaking a brick erases exactly its 6x2 pixels and counts it', () => {
  const r = runRom(rom, { maxCycles: 20000, until: (m) => V(m, 0xa) === 1 });
  assert.equal(r.reason, 'until');
  const bricksAndPaddle = (BREAKOUT_BRICKS - 1) * 12 + 8;
  assert.ok([bricksAndPaddle, bricksAndPaddle + 1].includes(r.machine.display.count())); // ball may be mid-redraw
});
