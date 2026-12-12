import test from 'node:test';
import assert from 'node:assert/strict';
import { assemble, evalExpr } from '../src/asm/assembler.js';
import { AsmError } from '../src/asm/tokenizer.js';

const hex = (r) => [...r.bytes].map((b) => b.toString(16).padStart(2, '0')).join('');

test('forward and backward labels resolve to absolute addresses', () => {
  const r = assemble('start: LD V0, 1\n JP end\n JP start\nend: CLS');
  assert.equal(hex(r), '6001' + '1206' + '1200' + '00e0');
  assert.equal(r.symbols.get('end'), 0x206);
});

test('custom origin shifts labels', () => {
  const r = assemble('top: JP top', { origin: 0x300 });
  assert.equal(hex(r), '1300');
});

test('db, dw and strings advance the address counter', () => {
  const r = assemble('data: db 1, 2, "hi"\n dw 0xABCD\nafter: CLS');
  assert.equal(hex(r), '0102' + '6869' + 'abcd' + '00e0');
  assert.equal(r.symbols.get('after'), 0x206);
});

test('equ constants in both syntaxes', () => {
  const r = assemble('SPEED equ 5\nlimit: equ SPEED+3\n LD V1, SPEED\n LD V2, limit');
  assert.equal(hex(r), '6105' + '6208');
});

test('org pads with zeros and rejects going backwards', () => {
  const r = assemble('CLS\n org 0x206\nx: RET');
  assert.equal(hex(r), '00e0' + '0000' + '0000' + '00ee');
  assert.equal(r.symbols.get('x'), 0x206);
  assert.throws(() => assemble('CLS\nCLS\n org 0x200'), /moves backwards/);
});

test('LD I, label and JP V0, label', () => {
  const r = assemble('LD I, spr\n JP V0, spr\nspr: db 0xF0');
  assert.equal(hex(r), 'a204' + 'b204' + 'f0');
});

test('errors: undefined and duplicate symbols, range, bad form', () => {
  assert.throws(() => assemble('JP nowhere'), /line 1: undefined symbol/);
  assert.throws(() => assemble('a: CLS\na: CLS'), /duplicate symbol/);
  assert.throws(() => assemble('LD V0, 300'), /out of range/);
  assert.throws(() => assemble('CLS\nDRW V0, V1, 16'), (e) => e instanceof AsmError && e.line === 2);
  assert.throws(() => assemble('db 300'), /out of byte range/);
  assert.throws(() => assemble('JP V1, 0x200'), /requires V0/);
});

test('listing records address and bytes per line', () => {
  const r = assemble('CLS\n; c\nRET');
  assert.deepEqual(r.listing.map((l) => [l.line, l.addr]), [[1, 0x200], [3, 0x202]]);
});

test('evalExpr supports + - and $', () => {
  const s = new Map([['a', 10]]);
  assert.equal(evalExpr('a+2-1', s, 1), 11);
  assert.equal(evalExpr('$+4', s, 1, 0x200), 0x204);
});
