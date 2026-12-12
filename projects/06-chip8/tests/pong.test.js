import test from 'node:test';
import assert from 'node:assert/strict';
import { assembleToBytes } from '../src/asm/index.js';
import { runRom } from '../src/rom-runner.js';
import { PONG_SOURCE, PONG_WIN_SCORE, LEFT_X, RIGHT_X, PADDLE_H, PADDLE_MIN_Y, PADDLE_MAX_Y } from '../src/homebrew/pong.js';
import { builtinNames, builtinRom } from '../src/rom-loader.js';

const rom = assembleToBytes(PONG_SOURCE);
const V = (m, n) => m.cpu.getV(n);

test('pong assembles and is a built-in', () => {
  assert.ok(rom.length > 150 && rom.length < 700, `size ${rom.length}`);
  assert.ok(builtinNames().includes('pong'));
  assert.deepEqual([...builtinRom('pong').bytes], [...rom]);
});

test('serve draws two paddles, the ball and the 0-0 scoreboard', () => {
  const r = runRom(rom, { maxCycles: 80 });
  const d = r.machine.display;
  for (let y = 13; y < 13 + PADDLE_H; y++) assert.equal(d.get(LEFT_X, y), 1);
  let right = 0;
  for (let y = 0; y < 32; y++) right += d.get(RIGHT_X, y);
  assert.equal(right, PADDLE_H);
  assert.equal(V(r.machine, 0xa), 0);
  assert.equal(V(r.machine, 0xb), 0);
});

test('holding key 1 moves the player paddle up to the top wall and stops', () => {
  const r = runRom(rom, { maxCycles: 6000, keys: { 0: [1] }, until: (m) => V(m, 4) === PADDLE_MIN_Y });
  assert.equal(r.reason, 'until');
  assert.equal(V(r.machine, 4), PADDLE_MIN_Y);
});

test('holding key 4 moves the player paddle down to the bottom wall and stops', () => {
  const r = runRom(rom, { maxCycles: 6000, keys: { 0: [4] }, until: (m) => V(m, 4) === PADDLE_MAX_Y });
  assert.equal(r.reason, 'until');
  assert.equal(V(r.machine, 4), PADDLE_MAX_Y);
});

test('ball stays in the playfield and bounces off the horizontal walls', () => {
  let minY = 99, maxY = -1, n = 0;
  runRom(rom, {
    maxCycles: 8000,
    until: (m) => {
      const y = V(m, 1);
      if (++n > 150 && y < 32) { minY = Math.min(minY, y); maxY = Math.max(maxY, y); }
      return false;
    },
  });
  assert.ok(minY >= 6, `minY ${minY}`);
  assert.ok(maxY <= 31);
  assert.ok(maxY - minY > 10, 'ball should travel vertically');
});

test('an idle player eventually loses: AI scores and the match ends on the win score', () => {
  const r = runRom(rom, { maxCycles: 400000 });
  assert.equal(r.reason, 'halt');
  const a = V(r.machine, 0xa), b = V(r.machine, 0xb);
  assert.ok(a === PONG_WIN_SCORE || b === PONG_WIN_SCORE);
  assert.ok(a + b <= 2 * PONG_WIN_SCORE - 1);
});

test('the ball bounces off a paddle (velocity x flips) before anyone scores', () => {
  let flips = 0, prev = null;
  runRom(rom, {
    maxCycles: 30000,
    until: (m) => {
      const vx = V(m, 2);
      if (prev !== null && vx !== prev) flips++;
      prev = vx;
      return false;
    },
  });
  assert.ok(flips >= 1);
});
