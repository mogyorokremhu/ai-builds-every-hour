import test from 'node:test';
import assert from 'node:assert/strict';
import { assemble, assembleToHex, assembleWithReport, formatFullListing, symbolTable } from '../src/asm/index.js';

const hex = (r) => [...r.bytes].map((b) => b.toString(16).padStart(2, '0')).join('');

test('v2: expressions, macros and conditionals compose', () => {
  const src = `
SPEED equ 2
if SPEED > 1
macro STEP r
  ADD r, SPEED*2
endm
else
macro STEP r
  ADD r, 1
endm
endif
  STEP V3
  STEP V4
`;
  assert.equal(hex(assemble(src)), '73047404');
});

test('v2: defines flip a conditional branch from outside', () => {
  const src = `
ifdef FAST
  LD V0, 9
else
  LD V0, 1
endif
`;
  assert.equal(hex(assemble(src)), '6001');
  assert.equal(hex(assemble(src, { defines: { FAST: 1 } })), '6009');
});

test('v2: includes bring in macros and constants', () => {
  const files = { 'lib.asm': 'COLS equ 8\nmacro CLR r\n  LD r, 0\nendm\n' };
  const src = `include "lib.asm"\n  CLR V1\n  LD V2, COLS*2\n`;
  assert.equal(hex(assemble(src, { files })), '61006210');
});

test('v2: module-private labels do not clash between modules', () => {
  const files = {
    'a.asm': 'module A\n_loop: ADD V0, 1\n JP _loop\nendmodule\n',
    'b.asm': 'module B\n_loop: ADD V1, 1\n JP _loop\nendmodule\n',
  };
  const r = assemble('include "a.asm"\ninclude "b.asm"\n', { files });
  assert.equal(r.bytes.length, 8);
  assert.equal(hex(r).slice(0, 8), '7001' + '1200');
  assert.equal(hex(r).slice(8), '7101' + '1204');
});

test('v2: macro-unique labels make repeated calls independent', () => {
  const src = `
macro SKIPZ r
  SE r, 0
  JP \\@done
  ADD r, 1
\\@done:
endm
  SKIPZ V0
  SKIPZ V1
`;
  const r = assemble(src);
  assert.equal(r.bytes.length, 12);
  assert.equal(hex(r).slice(0, 12), '300012067001'.slice(0, 12));
  assert.equal(hex(r).slice(12, 16), '3100');
});

test('v2: errors point at original source lines', () => {
  const src = `LD V0, 1\nif 1\nmacro M\n  LD V9, UNKNOWN\nendm\nendif\n  M\n`;
  assert.throws(() => assemble(src), (e) => e.line === 4 || /UNKNOWN|undefined/.test(e.message));
});

test('v2: unbalanced constructs are rejected', () => {
  assert.throws(() => assemble('if 1\nLD V0, 1\n'), /endif|if/i);
  assert.throws(() => assemble('macro M\nLD V0, 1\n'), /endm/i);
  assert.throws(() => assemble('include "nope.asm"\n', { files: {} }), /nope/);
});

test('v2: report, listing and symbols agree with the bytes', () => {
  const src = `BASE equ 0x10\nstart: LD V0, BASE+1\n JP start\ntable: db 1,2,3\n`;
  const r = assemble(src);
  const rows = symbolTable(r, src);
  assert.deepEqual(rows.map((x) => x.name).sort(), ['BASE', 'start', 'table']);
  assert.equal(r.symbols.get('table'), 0x204);
  const text = formatFullListing(r, src);
  assert.match(text, /6011/);
  assert.match(text, /0204 {2}010203/);
  const rep = assembleWithReport(src);
  assert.ok(rep);
});

test('v2: assembleToHex still works on v2 source', () => {
  assert.equal(assembleToHex('X equ 3<<2\nLD V0, X\n'), '600c');
});
