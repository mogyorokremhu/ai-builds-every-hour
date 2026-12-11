import test from 'node:test';
import assert from 'node:assert/strict';
import { decode, mnemonic } from '../src/decoder.js';

test('fields are extracted', () => {
  const d = decode(0xd123);
  assert.deepEqual([d.nibble, d.x, d.y, d.n, d.kk, d.nnn], [0xd, 1, 2, 3, 0x23, 0x123]);
  assert.equal(d.name, 'DRW');
});

test('mnemonics for the common opcodes', () => {
  const cases = { 0x00e0: 'CLS', 0x00ee: 'RET', 0x1234: 'JP', 0x2345: 'CALL', 0x6a02: 'LD_BYTE', 0x8124: 'ADD_REG', 0x812e: 'SHL', 0xa2ea: 'LD_I', 0xe19e: 'SKP', 0xf155: 'LD_MEM_STORE', 0xf10a: 'LD_KEY' };
  for (const [op, name] of Object.entries(cases)) assert.equal(mnemonic(Number(op)), name);
});

test('invalid forms are UNKNOWN', () => {
  for (const op of [0x5121, 0x8128, 0x9121, 0xe100, 0xf1ff]) assert.equal(mnemonic(op), 'UNKNOWN');
});
