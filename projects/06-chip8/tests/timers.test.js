import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { Timers, TICK_MS } from '../src/timers.js';

const make = (...words) => {
  const m = new Machine();
  m.loadRom(words.flatMap((w) => [w >> 8, w & 0xff]));
  return m;
};

test('Fx0A rewinds PC while no key is down', () => {
  const m = make(0xf30a);
  const pc = m.cpu.pc;
  m.step(); m.step();
  assert.equal(m.cpu.pc, pc);
  assert.equal(m.waitingForKey, true);
});

test('Fx0A stores the pressed key and continues', () => {
  const m = make(0xf30a, 0x6101);
  m.step();
  m.keypad.press(0xb);
  m.step();
  assert.equal(m.cpu.getV(3), 0xb);
  assert.equal(m.waitingForKey, false);
  m.step();
  assert.equal(m.cpu.getV(1), 1);
});

test('Fx15 / Fx07 round-trip the delay timer', () => {
  const m = make(0x6a05, 0xfa15, 0xf507);
  m.run(3);
  assert.equal(m.cpu.getV(5), 5);
  m.timers.tick(); m.timers.tick();
  assert.equal(m.timers.delay, 3);
});

test('Fx18 sets sound timer and beeping flag', () => {
  const m = make(0x6002, 0xf018);
  m.run(2);
  assert.equal(m.timers.beeping, true);
  m.timers.tick(); m.timers.tick();
  assert.equal(m.timers.beeping, false);
  m.timers.tick();
  assert.equal(m.timers.sound, 0);
});

test('advance converts milliseconds to 60 Hz ticks with carry', () => {
  const t = new Timers();
  t.delay = 10;
  assert.equal(t.advance(TICK_MS * 0.5), 0);
  assert.equal(t.advance(TICK_MS * 0.5), 1);
  assert.equal(t.advance(1000), 60 - 0 > 10 ? 60 : 60);
  assert.equal(t.delay, 0);
  assert.throws(() => t.advance(-1), RangeError);
});

test('reset clears timers and wait state', () => {
  const m = make(0x6009, 0xf015);
  m.run(2);
  m.reset();
  assert.equal(m.timers.delay, 0);
  assert.equal(m.waitingForKey, false);
});
