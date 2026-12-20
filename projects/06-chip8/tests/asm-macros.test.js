import test from 'node:test';
import assert from 'node:assert/strict';
import { assemble } from '../src/asm/assembler.js';
import { expandMacros } from '../src/asm/macros.js';
import { diagnose } from '../src/asm/diagnostics.js';

const hex = (r) => [...r.bytes].map((b) => b.toString(16).padStart(2, '0')).join('');

test('macro with parameters expands inline', () => {
  const r = assemble('macro SETV r, n\n  LD r, n\nendm\nSETV V3, 7\nSETV V4, 1+1\n');
  assert.equal(hex(r), '63076402');
});

test('zero-parameter macro and label before call', () => {
  const r = assemble('macro NOP2\n  ADD V0, 0\n  ADD V0, 0\nendm\nstart: NOP2\n  JP start\n');
  assert.equal(hex(r), '70007000' + '1200');
});

test('\\@ makes labels unique per expansion', () => {
  const src = 'macro WAIT n\n  LD V0, n\nloop\\@:\n  ADD V0, 255\n  SE V0, 0\n  JP loop\\@\nendm\nWAIT 3\nWAIT 5\n';
  const r = assemble(src);
  assert.ok(r.symbols.has('loop_m1'));
  assert.ok(r.symbols.has('loop_m2'));
  assert.equal(r.bytes.length, 16);
});

test('macros can call other macros', () => {
  const src = 'macro A x\n  LD V1, x\nendm\nmacro B x\n  A x\n  A x+1\nendm\nB 4\n';
  assert.equal(hex(assemble(src)), '61046105');
});

test('recursive macros are rejected', () => {
  const src = 'macro R\n  R\nendm\nR\n';
  assert.throws(() => assemble(src), /recursively/);
});

test('argument count mismatch is an error with the call-site line', () => {
  const d = diagnose('macro M a, b\n  LD a, b\nendm\n\nM V1\n');
  assert.equal(d.ok, false);
  assert.equal(d.errors[0].line, 5);
  assert.match(d.errors[0].message, /takes 2 argument/);
});

test('missing endm, stray endm and duplicate names fail', () => {
  assert.throws(() => expandMacros('macro X\n LD V0, 1\n'), /no endm/);
  assert.throws(() => expandMacros('endm\n'), /without macro/);
  assert.throws(() => expandMacros('macro X\nendm\nmacro x\nendm\n'), /already defined/);
});

test('errors inside expansion report the original call line', () => {
  const src = 'macro BAD\n  LD V0, 999\nendm\n\nBAD\n';
  assert.throws(() => assemble(src), /line 5/);
});

test('sources without macros are untouched', () => {
  const src = 'LD V0, 1\nJP 0x200';
  assert.equal(expandMacros(src).source, src);
});
