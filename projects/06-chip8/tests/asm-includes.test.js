import test from 'node:test';
import assert from 'node:assert/strict';
import { assemble } from '../src/asm/assembler.js';
import { resolveIncludes, applyModules } from '../src/asm/includes.js';

const hex = (r) => [...r.bytes].map((b) => b.toString(16).padStart(2, '0')).join('');

test('include splices a file in place', () => {
  const files = { 'consts.asm': 'SPEED equ 5\n' };
  const r = assemble('include "consts.asm"\nLD V0, SPEED\n', { files });
  assert.equal(hex(r), '6005');
});

test('nested includes are reported in order', () => {
  const files = { 'a.asm': 'include "b.asm"\nLD V1, 2', 'b.asm': 'LD V0, 1' };
  const r = resolveIncludes('include "a.asm"', files);
  assert.deepEqual(r.included, ['a.asm', 'b.asm']);
  assert.equal(hex(assemble('include "a.asm"', { files })), '60016102');
});

test('circular and missing includes are errors', () => {
  assert.throws(() => resolveIncludes('include "a"', { a: 'include "b"', b: 'include "a"' }), /circular/);
  assert.throws(() => resolveIncludes('include "nope"', {}), /not found/);
});

test('callback resolver works', () => {
  const r = assemble('include "x"', { files: (n) => (n === 'x' ? 'CLS' : undefined) });
  assert.equal(hex(r), '00e0');
});

test('module makes _labels private so two modules can reuse names', () => {
  const src = 'module A\n_loop: ADD V0, 1\n JP _loop\nendmodule\nmodule B\n_loop: ADD V1, 1\n JP _loop\nendmodule\n';
  const r = assemble(src, { files: {} });
  assert.equal(r.symbols.get('A__loop'), 0x200);
  assert.equal(r.symbols.get('B__loop'), 0x204);
  assert.equal(hex(r), '70011200' + '71011204');
});

test('module errors', () => {
  assert.throws(() => applyModules('module A\nmodule B\n'), /nested/);
  assert.throws(() => applyModules('endmodule'), /without module/);
  assert.throws(() => applyModules('module A\nCLS'), /never closed/);
});

test('private rename leaves strings and public names alone', () => {
  const out = applyModules('module M\ntxt: db "_x"\nJP _go\nendmodule');
  assert.match(out, /"_x"/);
  assert.match(out, /JP M__go/);
});
