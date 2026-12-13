import test from 'node:test';
import assert from 'node:assert/strict';
import { assembleToBytes } from '../src/asm/index.js';
import { runRom } from '../src/rom-runner.js';
import { CLOCK_SOURCE, CLOCK_X_HIGH, CLOCK_X_LOW, CLOCK_Y } from '../src/homebrew/clock.js';
import { builtinNames, builtinRom } from '../src/rom-loader.js';

const rom = assembleToBytes(CLOCK_SOURCE);
// 12 cycles per frame, so N timer ticks are about N*12 cycles.
const runTicks = (ticks) => runRom(rom, { maxCycles: ticks * 12 + 6, cyclesPerFrame: 12 });

test('clock assembles and is a built-in', () => {
  assert.ok(builtinNames().includes('hex clock'));
  assert.deepEqual([...builtinRom('hex clock').bytes], [...rom]);
});

test('starts at 00 and draws two digits', () => {
  const m = runTicks(5).machine;
  assert.equal(m.cpu.getV(6), 0);
  assert.equal(m.display.get(CLOCK_X_HIGH, CLOCK_Y), 1); // top-left of the 0 glyph
  assert.equal(m.display.get(CLOCK_X_LOW, CLOCK_Y), 1);
});

test('one second is 60 ticks: the counter reads 1 after ~65 ticks', () => {
  assert.equal(runTicks(40).machine.cpu.getV(6), 0);
  assert.equal(runTicks(70).machine.cpu.getV(6), 1);
});

test('the dot blinks with the half-second phase', () => {
  assert.equal(runTicks(5).machine.cpu.getV(7), 0);
  assert.equal(runTicks(35).machine.cpu.getV(7), 1);
});

test('high nibble shows after 16 seconds', () => {
  const m = runTicks(60 * 17).machine;
  assert.equal(m.cpu.getV(6), 16);
  // glyph "1" has its top row 0x20: pixel at x+2 set, x+0 clear
  assert.equal(m.display.get(CLOCK_X_HIGH, CLOCK_Y), 0);
  assert.equal(m.display.get(CLOCK_X_HIGH + 2, CLOCK_Y), 1);
});
