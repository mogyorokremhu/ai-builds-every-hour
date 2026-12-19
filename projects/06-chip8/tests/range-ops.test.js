import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { decode } from '../src/decoder.js';
import { disasmOp } from '../src/disasm.js';
import { assemble } from '../src/asm/index.js';

test('decoder and disassembler know 5xy2 / 5xy3', () => {
  assert.equal(decode(0x5233).name, 'LD_RANGE_LOAD');
  assert.equal(decode(0x5232 & 0xfff0 | 2).name, 'LD_RANGE_STORE');
  assert.equal(disasmOp(0x5242), 'SAVE V2, V4');
  assert.equal(disasmOp(0x5243), 'LOAD V2, V4');
  assert.equal(decode(0x5241).name, 'UNKNOWN');
});

test('assembler encodes SAVE / LOAD', () => {
  const { bytes } = assemble('SAVE V1, V3\nLOAD V4, V2');
  assert.deepEqual([...bytes].slice(0, 4), [0x51, 0x32, 0x54, 0x23]);
});

function run(src, cycles = 12) {
  const { bytes } = assemble(src);
  const m = new Machine();
  m.loadRom(bytes);
  for (let i = 0; i < cycles; i++) m.step();
  return m;
}

test('SAVE stores an ascending range without moving I', () => {
  const m = run('LD V2, 0x11\nLD V3, 0x22\nLD V4, 0x33\nLD I, 0x400\nSAVE V2, V4', 5);
  assert.deepEqual([0x400, 0x401, 0x402, 0x403].map((a) => m.memory.read(a)), [0x11, 0x22, 0x33, 0]);
  assert.equal(m.cpu.I, 0x400);
});

test('SAVE with x > y stores descending, LOAD with x > y reverses back', () => {
  const m = run('LD V1, 1\nLD V2, 2\nLD V3, 3\nLD I, 0x500\nSAVE V3, V1\nLOAD V5, V7', 6);
  assert.deepEqual([0x500, 0x501, 0x502].map((a) => m.memory.read(a)), [3, 2, 1]);
  assert.deepEqual([m.cpu.getV(5), m.cpu.getV(6), m.cpu.getV(7)], [3, 2, 1]);
});

test('LOAD ignores the Fx65 increment quirk and single register works', () => {
  const m = new Machine();
  m.setQuirks('default', { loadStoreIncrementsI: true });
  m.memory.write(0x600, 0xaa);
  m.cpu.setI(0x600);
  m.loadRom([0x55, 0x03]);
  m.step();
  assert.equal(m.cpu.getV(5), 0xaa);
  assert.equal(m.cpu.I, 0x600);
});
