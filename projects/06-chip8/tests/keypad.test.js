import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { Keypad } from '../src/keypad.js';
import { PROGRAM_START } from '../src/memory.js';

const make = (...words) => {
  const m = new Machine();
  m.loadRom(words.flatMap((w) => [w >> 8, w & 0xff]));
  return m;
};

test('keypad press/release/mask', () => {
  const k = new Keypad();
  assert.equal(k.firstDown(), -1);
  k.press(3); k.press(0xf);
  assert.equal(k.isDown(3), true);
  assert.equal(k.mask(), (1 << 3) | (1 << 15));
  assert.equal(k.firstDown(), 3);
  k.release(3);
  assert.equal(k.isDown(3), false);
  k.clear();
  assert.equal(k.mask(), 0);
});

test('keypad rejects bad keys', () => {
  assert.throws(() => new Keypad().press(16), RangeError);
  assert.throws(() => new Keypad().press(-1), RangeError);
});

test('Ex9E skips only when key pressed', () => {
  let m = make(0x6105, 0xe19e, 0x0000);
  m.keypad.press(5);
  m.step(); m.step();
  assert.equal(m.cpu.pc, PROGRAM_START + 6);
  m = make(0x6105, 0xe19e, 0x0000);
  m.step(); m.step();
  assert.equal(m.cpu.pc, PROGRAM_START + 4);
});

test('ExA1 skips only when key not pressed', () => {
  let m = make(0x6105, 0xe1a1, 0x0000);
  m.step(); m.step();
  assert.equal(m.cpu.pc, PROGRAM_START + 6);
  m = make(0x6105, 0xe1a1, 0x0000);
  m.keypad.press(5);
  m.step(); m.step();
  assert.equal(m.cpu.pc, PROGRAM_START + 4);
});

test('Vx high nibble ignored and reset clears keys', () => {
  const m = make(0x61f5, 0xe19e);
  m.keypad.press(5);
  m.step(); m.step();
  assert.equal(m.cpu.pc, PROGRAM_START + 6);
  m.reset();
  assert.equal(m.keypad.mask(), 0);
});
