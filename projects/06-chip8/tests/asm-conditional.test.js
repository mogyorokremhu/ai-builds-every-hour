import test from 'node:test';
import assert from 'node:assert/strict';
import { assemble } from '../src/asm/assembler.js';
import { resolveConditionals } from '../src/asm/conditional.js';

const hex = (r) => [...r.bytes].map((b) => b.toString(16).padStart(2, '0')).join('');

test('if / else picks a branch by constant', () => {
  const src = 'DEBUG equ 1\nif DEBUG\n  LD V0, 1\nelse\n  LD V0, 2\nendif\n';
  assert.equal(hex(assemble(src)), '6001');
  assert.equal(hex(assemble(src.replace('equ 1', 'equ 0'))), '6002');
});

test('ifdef / ifndef with define and predefined symbols', () => {
  const src = 'ifdef FAST\n LD V1, 9\nendif\nifndef FAST\n LD V1, 3\nendif\n';
  assert.equal(hex(assemble(src)), '6103');
  assert.equal(hex(assemble(src, { defines: { FAST: 1 } })), '6109');
  assert.equal(hex(assemble('define FAST\n' + src)), '6109');
});

test('elif chain takes first true branch only', () => {
  const src = 'define MODE 2\nif MODE == 1\n LD V0, 1\nelif MODE == 2\n LD V0, 2\nelif MODE == 2\n LD V0, 3\nelse\n LD V0, 4\nendif\n';
  assert.equal(hex(assemble(src)), '6002');
});

test('nested conditionals and && / || / !', () => {
  const src = 'define A 1\ndefine B 0\nif A && !B\n if B || A\n  LD V2, 5\n else\n  LD V2, 6\n endif\nendif\n';
  assert.equal(hex(assemble(src)), '6205');
});

test('inactive branches may hold macros and bad code; line numbers stay aligned', () => {
  const src = 'if 0\nmacro X\n  garbage here\nendm\nendif\nLD V0, 1\n';
  const r = resolveConditionals(src);
  assert.equal(r.source.split('\n').length, 7);
  assert.equal(hex(assemble(src)), '6001');
  assert.throws(() => assemble('if 0\nendif\nbogus 1\n'), (e) => e.line === 3);
});

test('structure errors are reported', () => {
  assert.throws(() => assemble('endif\n'), /endif without if/);
  assert.throws(() => assemble('if 1\nLD V0, 1\n'), /without endif/);
  assert.throws(() => assemble('if 1\nelse\nelse\nendif\n'), /after else/);
  assert.throws(() => assemble('else\n'), /else without if/);
});

test('comparison operators and undef', () => {
  const src = 'define N 5\nif N >= 5 && N < 6\n LD V3, 1\nendif\nundef N\nifdef N\n LD V3, 2\nendif\n';
  assert.equal(hex(assemble(src)), '6301');
});
