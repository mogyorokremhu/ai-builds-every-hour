import test from 'node:test';
import assert from 'node:assert/strict';
import { evaluate } from '../src/asm/expr.js';
import { assemble } from '../src/asm/assembler.js';

const none = new Map();
const hex = (r) => [...r.bytes].map((b) => b.toString(16).padStart(2, '0')).join('');

test('precedence: multiplication binds tighter than addition', () => {
  assert.equal(evaluate('2+3*4', none), 14);
  assert.equal(evaluate('(2+3)*4', none), 20);
  assert.equal(evaluate('10-4-3', none), 3);
});

test('bitwise and shift operators follow C-like order', () => {
  assert.equal(evaluate('1<<4|3', none), 19);
  assert.equal(evaluate('0xF0 & 0x3C ^ 1', none), 0x31);
  assert.equal(evaluate('256>>2+1', none), 32);
  assert.equal(evaluate('~0 & 0xFF', none), 255);
});

test('unary operators, division and modulo', () => {
  assert.equal(evaluate('-3+5', none), 2);
  assert.equal(evaluate('--4', none), 4);
  assert.equal(evaluate('-7/2', none), -3);
  assert.equal(evaluate('17%5', none), 2);
});

test('number literal styles, char literals and $', () => {
  assert.equal(evaluate('$1F+%101+0b11', none), 31 + 5 + 3);
  assert.equal(evaluate("'A'+1", none), 66);
  assert.equal(evaluate('$+2', none, 1, 0x300), 0x302);
});

test('symbols resolve through the map', () => {
  const syms = new Map([['W', 8], ['base.x', 0x300]]);
  assert.equal(evaluate('W*2+base.x', syms), 0x310);
});

test('errors: undefined symbol, division by zero, unbalanced parens, trailing junk', () => {
  assert.throws(() => evaluate('nope+1', none, 4), /line 4: undefined symbol "nope"/);
  assert.throws(() => evaluate('1/0', none), /division by zero/);
  assert.throws(() => evaluate('(1+2', none), /missing "\)"/);
  assert.throws(() => evaluate('1 2', none), /bad expression/);
  assert.throws(() => evaluate('1+', none), /incomplete/);
  assert.throws(() => evaluate('1<<40', none), /shift count/);
});

test('instruction operands accept expressions', () => {
  const r = assemble('SPEED equ 3\n LD V1, SPEED*4+1\n ADD V2, (SPEED<<1)-1\n LD I, data+2\ndata: db 0');
  assert.equal(hex(r), '610d' + '7205' + 'a208' + '00');
});

test('jump targets can be label arithmetic and use $', () => {
  const r = assemble('top: CLS\n JP top+2\n JP $');
  assert.equal(hex(r), '00e0' + '1202' + '1204');
});

test('range checks still apply to expression results', () => {
  assert.throws(() => assemble('LD V0, 200+100'), /out of range/);
  assert.throws(() => assemble('DRW V0, V1, 8*2'), /out of range/);
});

test('plain junk operands are still rejected', () => {
  assert.throws(() => assemble('LD V0, @@'), /bad operand/);
});
