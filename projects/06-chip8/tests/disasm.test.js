import test from 'node:test';
import assert from 'node:assert/strict';
import { disasmOp, disassemble, formatDisasm } from '../src/disasm.js';
import { assembleToBytes } from '../src/asm/index.js';

const cases = {
  0x00e0: 'CLS', 0x00ee: 'RET', 0x1234: 'JP 0x234', 0x2abc: 'CALL 0xABC',
  0x3a10: 'SE VA, 0x10', 0x4b20: 'SNE VB, 0x20', 0x5120: 'SE V1, V2', 0x6005: 'LD V0, 0x05',
  0x7fff: 'ADD VF, 0xFF', 0x8120: 'LD V1, V2', 0x8121: 'OR V1, V2', 0x8122: 'AND V1, V2',
  0x8123: 'XOR V1, V2', 0x8124: 'ADD V1, V2', 0x8125: 'SUB V1, V2', 0x8126: 'SHR V1, V2',
  0x8127: 'SUBN V1, V2', 0x812e: 'SHL V1, V2', 0x9120: 'SNE V1, V2', 0xa123: 'LD I, 0x123',
  0xb300: 'JP V0, 0x300', 0xc3ff: 'RND V3, 0xFF', 0xd125: 'DRW V1, V2, 5', 0xe29e: 'SKP V2',
  0xe2a1: 'SKNP V2', 0xf307: 'LD V3, DT', 0xf30a: 'LD V3, K', 0xf315: 'LD DT, V3',
  0xf318: 'LD ST, V3', 0xf31e: 'ADD I, V3', 0xf329: 'LD F, V3', 0xf333: 'LD B, V3',
  0xf355: 'LD [I], V3', 0xf365: 'LD V3, [I]',
};

test('every opcode form disassembles to the expected text', () => {
  for (const [op, text] of Object.entries(cases)) assert.equal(disasmOp(Number(op)), text);
});

test('invalid words become dw', () => {
  assert.equal(disasmOp(0x5121), 'dw 0x5121');
  assert.equal(disasmOp(0xe2ff), 'dw 0xE2FF');
  assert.equal(disasmOp(0xf3ff), 'dw 0xF3FF');
  assert.equal(disasmOp(0x8128), 'dw 0x8128');
});

test('round trip: assemble(disasm(op)) gives the same opcode', () => {
  for (const op of Object.keys(cases).map(Number)) {
    const b = assembleToBytes(disasmOp(op));
    assert.equal((b[0] << 8) | b[1], op, disasmOp(op));
  }
});

test('disassemble ranges, origin and odd tail', () => {
  const lines = disassemble([0x60, 0x05, 0x12, 0x00, 0xff], { origin: 0x300 });
  assert.equal(lines.length, 3);
  assert.equal(lines[1].addr, 0x302);
  assert.equal(lines[2].text, 'db 0xFF');
  assert.match(formatDisasm(lines), /^0300  6005  LD V0, 0x05\n0302  1200  JP 0x200/);
});
