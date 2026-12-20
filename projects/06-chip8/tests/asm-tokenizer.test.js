import test from 'node:test';
import assert from 'node:assert/strict';
import { tokenizeLine, tokenize, parseNumber, parseOperand, AsmError } from '../src/asm/tokenizer.js';
import { MNEMONICS, findForm } from '../src/asm/mnemonics.js';

test('parseNumber handles decimal, hex and binary', () => {
  assert.equal(parseNumber('42'), 42);
  assert.equal(parseNumber('0x1F'), 31);
  assert.equal(parseNumber('$ff'), 255);
  assert.equal(parseNumber('0b101'), 5);
  assert.equal(parseNumber('%11'), 3);
  assert.equal(parseNumber('foo'), null);
});

test('parseOperand classifies operands', () => {
  assert.deepEqual(parseOperand('VA', 1), { kind: 'reg', value: 10 });
  assert.deepEqual(parseOperand('dt', 1), { kind: 'special', value: 'DT' });
  assert.deepEqual(parseOperand('[I]', 1), { kind: 'indirect', value: 'I' });
  assert.deepEqual(parseOperand('loop', 1), { kind: 'ident', value: 'loop' });
  assert.deepEqual(parseOperand('1+2', 3), { kind: 'expr', value: '1+2' });
  assert.throws(() => parseOperand('@@', 3), AsmError);
});

test('tokenizeLine splits label, mnemonic and operands', () => {
  const t = tokenizeLine('start: LD V1, 0x20 ; set', 5);
  assert.equal(t.label, 'start');
  assert.equal(t.name, 'LD');
  assert.equal(t.operands.length, 2);
  assert.equal(t.operands[1].value, 0x20);
});

test('label-only, comment-only and directives', () => {
  assert.equal(tokenizeLine('loop:', 1).name, null);
  assert.equal(tokenizeLine('; nothing', 1).label, null);
  const d = tokenizeLine('  .db 1, 2, "a;b"', 2);
  assert.equal(d.directive, true);
  assert.equal(d.name, 'DB');
  assert.deepEqual(d.raw, ['1', '2', '"a;b"']);
});

test('errors carry line numbers', () => {
  assert.throws(() => tokenizeLine('LD V1,,2', 9), /line 9/);
  assert.throws(() => tokenizeLine('DB "oops', 4), /unterminated/);
});

test('tokenize drops blank lines', () => {
  const toks = tokenize('CLS\n\n; c\nRET\n');
  assert.deepEqual(toks.map((t) => t.line), [1, 4]);
});

test('findForm picks the right LD form and encodes', () => {
  const enc = (src) => {
    const t = tokenizeLine(src, 1);
    const f = findForm(t.name, t.operands);
    return f && f.encode(t.operands.map((o) => o.value));
  };
  assert.equal(enc('LD V1, 0x20'), 0x6120);
  assert.equal(enc('LD V1, V2'), 0x8120);
  assert.equal(enc('LD I, 0x300'), 0xa300);
  assert.equal(enc('LD V3, DT'), 0xf307);
  assert.equal(enc('LD [I], V4'), 0xf455);
  assert.equal(enc('LD V4, [I]'), 0xf465);
  assert.equal(enc('ADD V1, 5'), 0x7105);
  assert.equal(enc('ADD I, V2'), 0xf21e);
  assert.equal(enc('DRW V0, V1, 5'), 0xd015);
  assert.equal(enc('SE V1, V2'), 0x5120);
  assert.equal(enc('SNE V1, 7'), 0x4107);
  assert.equal(enc('JP 0x200'), 0x1200);
  assert.equal(enc('JP V0, 0x300'), 0xb300);
  assert.equal(enc('SKNP V9'), 0xe9a1);
  assert.equal(enc('FOO V1'), null);
});

test('every mnemonic has at least one form', () => {
  for (const [name, forms] of Object.entries(MNEMONICS)) assert.ok(forms.length > 0, name);
});
