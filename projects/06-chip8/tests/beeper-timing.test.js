import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { SilentBeeper, WebAudioBeeper, createBeeper } from '../src/beeper.js';
import { TICK_MS } from '../src/timers.js';

const make = (...words) => {
  const m = new Machine();
  m.loadRom(words.flatMap((w) => [w >> 8, w & 0xff]));
  return m;
};

test('silent beeper counts only transitions', () => {
  const b = new SilentBeeper();
  b.set(true); b.set(true); b.set(false); b.set(false);
  assert.equal(b.starts, 1);
  assert.equal(b.stops, 1);
  assert.equal(b.on, false);
});

test('sound timer drives the beeper through advanceTime', () => {
  const m = make(0x6003, 0xf018); // V0=3, ST=V0
  m.run(2);
  m.advanceTime(1);
  assert.equal(m.beeper.on, true);
  m.advanceTime(TICK_MS * 3);
  assert.equal(m.beeper.on, false);
  assert.equal(m.beeper.starts, 1);
  assert.equal(m.beeper.stops, 1);
});

test('reset silences a sounding beeper', () => {
  const m = make(0x6005, 0xf018);
  m.run(2);
  m.advanceTime(1);
  m.reset();
  assert.equal(m.beeper.on, false);
});

test('fractional time accumulates into whole ticks', () => {
  const m = make(0x600a, 0xf015, 0xf107); // V0=10, DT=V0, V1=DT
  m.run(2);
  assert.equal(m.advanceTime(TICK_MS / 2), 0);
  assert.equal(m.advanceTime(TICK_MS / 2), 1);
  m.step();
  assert.equal(m.cpu.getV(1), 9);
});

test('Fx0A resumes after key press following timer advance', () => {
  const m = make(0xf20a, 0x6401);
  m.step();
  m.advanceTime(100);
  assert.equal(m.waitingForKey, true);
  m.keypad.press(7);
  m.step(); m.step();
  assert.equal(m.cpu.getV(2), 7);
  assert.equal(m.cpu.getV(4), 1);
});

test('WebAudioBeeper falls back to stub without AudioContext, and uses a supplied one', () => {
  const stub = new WebAudioBeeper();
  stub.start();
  assert.equal(stub.on, true);
  stub.stop();
  assert.equal(stub.on, false);
  const log = [];
  const ctx = {
    destination: {},
    createOscillator: () => ({ frequency: {}, connect(g) { return g; }, start() { log.push('start'); }, stop() { log.push('stop'); }, disconnect() {} }),
    createGain: () => ({ gain: {}, connect(d) { return d; } }),
  };
  const b = new WebAudioBeeper({ audioContext: ctx, frequency: 600 });
  b.start(); b.stop();
  assert.deepEqual(log, ['start', 'stop']);
  assert.ok(createBeeper() instanceof SilentBeeper);
});
