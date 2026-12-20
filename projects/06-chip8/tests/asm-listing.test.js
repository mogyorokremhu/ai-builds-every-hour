import test from 'node:test';
import assert from 'node:assert/strict';
import { assemble } from '../src/asm/assembler.js';
import { symbolTable, formatSymbols, formatFullListing, memoryMap, assembleWithReport, constantNames } from '../src/asm/listing.js';

const SRC = `SPEED equ 5
start:
  LD V0, SPEED   ; set
  JP start
data: db 1,2,3,4,5,6
`;

test('constants vs labels are told apart', () => {
  assert.deepEqual([...constantNames(SRC)], ['SPEED']);
  const rows = symbolTable(assemble(SRC), SRC);
  assert.deepEqual(rows.map((r) => [r.name, r.kind]), [['data', 'label'], ['SPEED', 'const'], ['start', 'label']]);
});

test('symbol table can sort by value', () => {
  const rows = symbolTable(assemble(SRC), SRC, 'value');
  assert.equal(rows[0].name, 'SPEED');
  assert.equal(rows[rows.length - 1].name, 'data');
  assert.match(formatSymbols(assemble(SRC), SRC), /start\s+0200\s+label/);
});

test('listing shows address, bytes and original text; long data wraps', () => {
  const text = formatFullListing(assemble(SRC), SRC);
  assert.match(text, /0200 {2}6005 {6}.*LD V0, SPEED/);
  assert.match(text, /0204 {2}01020304/);
  assert.match(text, /0208 {2}0506/);
  assert.equal(text.split('\n').length, 7);
});

test('memory map merges contiguous spans', () => {
  assert.deepEqual(memoryMap(assemble(SRC)), [{ start: 0x200, end: 0x20a, size: 10 }]);
  const gap = memoryMap(assemble('CLS\norg 0x210\nCLS\n'));
  assert.equal(gap.length, 1);
});

test('assembleWithReport bundles everything', () => {
  const { result, text } = assembleWithReport(SRC);
  assert.equal(result.bytes.length, 10);
  assert.match(text, /MEMORY MAP/);
  assert.match(text, /total 10 bytes/);
});
