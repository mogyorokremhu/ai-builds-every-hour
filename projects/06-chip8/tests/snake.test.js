import test from 'node:test';
import assert from 'node:assert/strict';
import { assembleToBytes } from '../src/asm/index.js';
import { runRom } from '../src/rom-runner.js';
import { SNAKE_SOURCE, SNAKE_START, SNAKE_WIN_SCORE } from '../src/homebrew/snake.js';
import { builtinNames, builtinRom } from '../src/rom-loader.js';

const rom = assembleToBytes(SNAKE_SOURCE);
const V = (m, n) => m.cpu.getV(n);
const CELL = [0xc0, 0xc0];

test('snake assembles and is a built-in', () => {
  assert.ok(rom.length > 150 && rom.length < 700, `size ${rom.length}`);
  assert.ok(builtinNames().includes('snake'));
  assert.deepEqual([...builtinRom('snake').bytes], [...rom]);
});

test('start screen: a 3-cell snake plus one apple (16 lit pixels)', () => {
  const r = runRom(rom, { maxCycles: 120 });
  assert.equal(V(r.machine, 3), SNAKE_START.y);
  assert.equal(r.machine.display.count(), 4 * (SNAKE_START.length + 1));
});

test('snake moves right by default, one cell (2 px) per step', () => {
  const xs = new Set();
  runRom(rom, { maxCycles: 600, until: (m) => { xs.add(V(m, 2)); return false; } });
  assert.ok(xs.has(SNAKE_START.x) && xs.has(SNAKE_START.x + 2) && xs.has(SNAKE_START.x + 4));
});

test('holding 2 turns the snake upwards', () => {
  const r = runRom(rom, { maxCycles: 4000, keys: { 0: [2] }, until: (m) => m.cycles > 60 && V(m, 3) <= 8 });
  assert.equal(r.reason, 'until');
  assert.equal(V(r.machine, 2), SNAKE_START.x);
});

test('the snake cannot reverse straight into itself', () => {
  const r = runRom(rom, { maxCycles: 1500, keys: { 0: [4] } }); // left while moving right is ignored
  assert.ok(V(r.machine, 2) > SNAKE_START.x);
});

test('an idle snake hits the right wall, the game ends and the score shows', () => {
  const r = runRom(rom, { maxCycles: 100000 });
  assert.equal(r.reason, 'halt');
  assert.equal(V(r.machine, 2), 64);
  assert.ok(r.machine.display.count() > 0 && r.machine.display.count() < 40);
});

test('eating an apple scores and grows the snake by one cell', () => {
  let placed = false, hit = null;
  const r = runRom(rom, {
    maxCycles: 20000,
    until: (m) => {
      if (!placed && m.cycles >= 300) {
        const d = m.display;
        d.drawSprite(V(m, 6), V(m, 7), CELL); // erase the random apple
        m.cpu.setV(6, 40); m.cpu.setV(7, SNAKE_START.y);
        d.drawSprite(40, SNAKE_START.y, CELL);
        placed = true;
      }
      if (placed && hit === null && V(m, 10) === 1) hit = m.cycles;
      return hit !== null && m.cycles > hit + 200;
    },
  });
  assert.equal(r.reason, 'until');
  assert.equal(V(r.machine, 10), 1);
  assert.equal(((V(r.machine, 8) - V(r.machine, 9)) & 0x3f) / 2 + 1, SNAKE_START.length + 1);
});

test('reaching the win score draws the winner bar and halts', () => {
  let placed = false;
  const r = runRom(rom, {
    maxCycles: 20000,
    until: (m) => {
      if (!placed && m.cycles >= 300) {
        m.display.drawSprite(V(m, 6), V(m, 7), CELL);
        m.cpu.setV(6, 40); m.cpu.setV(7, SNAKE_START.y);
        m.display.drawSprite(40, SNAKE_START.y, CELL);
        m.cpu.setV(10, SNAKE_WIN_SCORE - 1);
        placed = true;
      }
      return false;
    },
  });
  assert.equal(r.reason, 'halt');
  assert.equal(V(r.machine, 10), SNAKE_WIN_SCORE);
  for (let x = 0; x < 64; x++) assert.equal(r.machine.display.get(x, 0), 1);
});
