import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { PROGRAM_START } from '../src/memory.js';

const rom = (...words) => words.flatMap((w) => [w >> 8, w & 0xff]);
const make = (...words) => {
  const m = new Machine();
  m.loadRom(rom(...words));
  return m;
};

test('3xkk skips when equal, not otherwise', () => {
  let m = make(0x6105, 0x3105, 0x0000);
  m.step(); m.step();
  assert.equal(m.cpu.pc, PROGRAM_START + 6);
  m = make(0x6105, 0x3106, 0x0000);
  m.step(); m.step();
  assert.equal(m.cpu.pc, PROGRAM_START + 4);
});

test('4xkk skips when not equal', () => {
  let m = make(0x6105, 0x4106);
  m.step(); m.step();
  assert.equal(m.cpu.pc, PROGRAM_START + 6);
  m = make(0x6105, 0x4105);
  m.step(); m.step();
  assert.equal(m.cpu.pc, PROGRAM_START + 4);
});

test('5xy0 and 9xy0 compare registers', () => {
  let m = make(0x6107, 0x6207, 0x5120);
  m.step(); m.step(); m.step();
  assert.equal(m.cpu.pc, PROGRAM_START + 8);
  m = make(0x6107, 0x6208, 0x9120);
  m.step(); m.step(); m.step();
  assert.equal(m.cpu.pc, PROGRAM_START + 8);
  m = make(0x6107, 0x6207, 0x9120);
  m.step(); m.step(); m.step();
  assert.equal(m.cpu.pc, PROGRAM_START + 6);
});

test('6xkk loads and 7xkk adds with wrap, leaving VF alone', () => {
  const m = make(0x6AF0, 0x7A20, 0x6F01, 0x7FFF);
  m.step();
  assert.equal(m.cpu.getV(0xa), 0xf0);
  m.step();
  assert.equal(m.cpu.getV(0xa), 0x10);
  m.step(); m.step();
  assert.equal(m.cpu.getV(0xf), 0x00); // 1 + 0xFF wraps to 0, no carry flag set
});

test('Annn sets I and Bnnn jumps with V0 offset', () => {
  const m = make(0xA123, 0x6004, 0xB300);
  m.step();
  assert.equal(m.cpu.I, 0x123);
  m.step(); m.step();
  assert.equal(m.cpu.pc, 0x304);
});
