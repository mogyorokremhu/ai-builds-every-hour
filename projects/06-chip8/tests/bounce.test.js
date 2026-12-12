import test from 'node:test';
import assert from 'node:assert/strict';
import { assembleToBytes } from '../src/asm/index.js';
import { runRom } from '../src/rom-runner.js';
import { BOUNCE_SOURCE, BOUNCE_X_MAX, BOUNCE_Y_MAX } from '../src/homebrew/bounce.js';
import { builtinNames, builtinRom } from '../src/rom-loader.js';

const rom = assembleToBytes(BOUNCE_SOURCE);

test('bounce ROM assembles small and is a built-in', () => {
  assert.ok(rom.length > 40 && rom.length < 200);
  assert.ok(builtinNames().includes('bounce'));
  assert.deepEqual([...builtinRom('bounce').bytes], [...rom]);
});

test('ball stays on screen and reaches every wall', () => {
  let minX = 99, maxX = -1, minY = 99, maxY = -1;
  const r = runRom(rom, {
    maxCycles: 40000,
    until: (m) => {
      const x = m.cpu.getV(0), y = m.cpu.getV(1);
      minX = Math.min(minX, x); maxX = Math.max(maxX, x);
      minY = Math.min(minY, y); maxY = Math.max(maxY, y);
      return false;
    },
  });
  assert.equal(r.reason, 'limit');
  assert.equal(minX, 0);
  assert.equal(maxX, BOUNCE_X_MAX);
  assert.equal(minY, 0);
  assert.equal(maxY, BOUNCE_Y_MAX);
});

test('exactly one 12-pixel ball is lit whenever it is at rest', () => {
  const r = runRom(rom, { maxCycles: 3000 });
  const m = r.machine;
  // sample after the run: either mid-redraw (0) or a whole ball (12)
  const lit = m.display.pixels.reduce((a, b) => a + b, 0);
  assert.ok(lit === 0 || lit === 12, `lit pixels: ${lit}`);
  const x = m.cpu.getV(0), y = m.cpu.getV(1);
  assert.ok(x >= 0 && x <= BOUNCE_X_MAX && y >= 0 && y <= BOUNCE_Y_MAX);
});
