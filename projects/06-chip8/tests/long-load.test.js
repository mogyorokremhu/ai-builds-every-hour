import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { decode } from '../src/decoder.js';
import { disasmOp, disassemble } from '../src/disasm.js';
import { assemble } from '../src/asm/index.js';

test('decoder names F000 and the disassembler reads the following word', () => {
  assert.equal(decode(0xf000).name, 'LD_I_LONG');
  assert.equal(disasmOp(0xf000, 0x0345), 'LDL I, 0x0345');
  const lines = disassemble([0xf0, 0x00, 0x04, 0x56, 0x60, 0x01], { origin: 0x200 });
  assert.equal(lines.length, 2);
  assert.equal(lines[0].text, 'LDL I, 0x0456');
  assert.equal(lines[1].addr, 0x204);
});

test('assembler emits four bytes for LDL and labels after it shift', () => {
  const { bytes, symbols } = assemble('LDL I, 0x0abc\nend: JP end');
  assert.deepEqual([...bytes].slice(0, 4), [0xf0, 0x00, 0x0a, 0xbc]);
  assert.equal(symbols.get('end'), 0x204);
  assert.throws(() => assemble('LDL I, 70000'));
});

test('F000 loads I and skips over its operand word', () => {
  const { bytes } = assemble('LDL I, 0x0bcd\nLD V0, 0x07');
  const m = new Machine();
  m.loadRom(bytes);
  m.step();
  assert.equal(m.cpu.I, 0x0bcd);
  assert.equal(m.cpu.pc, 0x204);
  m.step();
  assert.equal(m.cpu.getV(0), 7);
});

test('I keeps 16 bits but memory access above 4 KiB throws', () => {
  const { bytes } = assemble('LDL I, 0x2000\nLD V0, [I]');
  const m = new Machine();
  m.loadRom(bytes);
  m.step();
  assert.equal(m.cpu.I, 0x2000);
  assert.throws(() => m.step(), RangeError);
});

test('a skip instruction jumps over the whole 4-byte F000 instruction', () => {
  const { bytes } = assemble('LD V0, 1\nSE V0, 1\nLDL I, 0x0300\nLD V1, 9');
  const m = new Machine();
  m.loadRom(bytes);
  for (let i = 0; i < 2; i++) m.step();
  assert.equal(m.cpu.pc, 0x208);
  m.step();
  assert.equal(m.cpu.getV(1), 9);
  assert.equal(m.cpu.I, 0);
});
