import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine, UnknownOpcodeError } from '../src/machine.js';

const run = (words, steps = words.length) => {
  const m = new Machine();
  m.loadRom(words.flatMap((w) => [w >> 8, w & 0xff]));
  for (let i = 0; i < steps; i++) m.step();
  return m;
};

test('Fx33 stores BCD digits', () => {
  const m = run([0x60fe, 0xa300, 0xf033]);
  assert.deepEqual([...m.memory.bytes.slice(0x300, 0x303)], [2, 5, 4]);
});

test('Fx33 handles small values', () => {
  const m = run([0x6007, 0xa300, 0xf033]);
  assert.deepEqual([...m.memory.bytes.slice(0x300, 0x303)], [0, 0, 7]);
});

test('Fx1E adds to I, wraps at 12 bits, leaves VF alone', () => {
  let m = run([0xa010, 0x6005, 0xf01e]);
  assert.equal(m.cpu.I, 0x15);
  m = run([0xaffe, 0x6005, 0x6f09, 0xf01e]);
  assert.equal(m.cpu.I, 0x003);
  assert.equal(m.cpu.getV(0xf), 9);
});

test('Fx55 stores V0..Vx inclusive and keeps I', () => {
  const m = run([0x6011, 0x6122, 0x6233, 0xa400, 0xf155]);
  assert.deepEqual([...m.memory.bytes.slice(0x400, 0x403)], [0x11, 0x22, 0]);
  assert.equal(m.cpu.I, 0x400);
});

test('Fx65 loads V0..Vx', () => {
  const m = new Machine();
  m.loadRom([0xa5, 0x00, 0xf2, 0x65]);
  m.memory.write(0x500, 7); m.memory.write(0x501, 8); m.memory.write(0x502, 9); m.memory.write(0x503, 10);
  m.step(); m.step();
  assert.deepEqual([0, 1, 2, 3].map((r) => m.cpu.getV(r)), [7, 8, 9, 0]);
});

test('store then load round-trips a full register file', () => {
  const setup = Array.from({ length: 16 }, (_, r) => 0x6000 | (r << 8) | (r * 16 + 3));
  const m = run([...setup, 0xa600, 0xff55]);
  for (let r = 0; r < 16; r++) m.cpu.setV(r, 0);
  m.memory.loadRom([0xa6, 0x00, 0xff, 0x65], 0x700);
  m.cpu.setPc(0x700);
  m.step(); m.step();
  assert.equal(m.cpu.getV(15), 15 * 16 + 3);
  assert.equal(m.cpu.getV(4), 4 * 16 + 3);
});

test('out-of-range store throws RangeError', () => {
  assert.throws(() => run([0xafff, 0xf155]), RangeError);
});

test('unsupported Fx opcode still raises UnknownOpcodeError', () => {
  assert.throws(() => run([0xf030]), UnknownOpcodeError);
});

test('opcode table coverage: every Phase 2 mnemonic has a handler', () => {
  const m = new Machine();
  for (const n of ['JP', 'CALL', 'RET', 'LD_BYTE', 'ADD_BYTE', 'LD_I', 'JP_V0', 'OR', 'AND', 'XOR', 'ADD_REG', 'SUB', 'SHR', 'SUBN', 'SHL', 'RND', 'ADD_I', 'LD_BCD', 'LD_MEM_STORE', 'LD_MEM_LOAD']) {
    assert.equal(typeof m.handlers[n], 'function', n);
  }
});
