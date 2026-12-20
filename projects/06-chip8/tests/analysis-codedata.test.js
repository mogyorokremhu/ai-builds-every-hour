import test from 'node:test';
import assert from 'node:assert/strict';
import { assembleToBytes } from '../src/asm/index.js';
import { separateCodeData, summarize, kindAt, formatSeparation, isValidOpcode, iReferences } from '../src/analysis/codedata.js';
import { buildCfg } from '../src/analysis/cfg.js';

const src = `
start: LD I, sprite
  DRW V0, V1, 2
  LD I, table
  JP start
sprite: db 0xF0, 0x90
table: db 0xFF, 0xFF, 0xFF, 0x01, 0x02
`;
const bytes = assembleToBytes(src);

test('opcode validity', () => {
  assert.ok(isValidOpcode(0x00e0));
  assert.ok(isValidOpcode(0x6a05));
  assert.ok(!isValidOpcode(0x5ab1));
});

test('I references found', () => {
  const refs = iReferences(buildCfg(bytes));
  assert.deepEqual([...refs.keys()], [0x208, 0x20a]);
});

test('code, sprite and data are separated', () => {
  const sep = separateCodeData(bytes);
  assert.equal(kindAt(sep, 0x200), 'code');
  assert.equal(kindAt(sep, 0x207), 'code');
  assert.equal(kindAt(sep, 0x208), 'sprite');
  assert.equal(kindAt(sep, 0x209), 'sprite');
  assert.equal(kindAt(sep, 0x20a), 'sprite');
});

test('regions tile the ROM without gaps', () => {
  const sep = separateCodeData(bytes);
  let a = sep.origin;
  for (const r of sep.regions) { assert.equal(r.start, a); a = r.end; }
  assert.equal(a, sep.end);
});

test('zero padding and maybe-code', () => {
  const b = assembleToBytes('top: JP top\ndb 0,0,0,0\nLD V0, 1\nLD V1, 2\n');
  const sep = separateCodeData(b);
  assert.equal(kindAt(sep, 0x202), 'padding');
  assert.equal(kindAt(sep, 0x206), 'maybe-code');
});

test('summary and formatting', () => {
  const sep = separateCodeData(bytes);
  const s = summarize(sep);
  assert.equal(s.code + s.sprite, bytes.length);
  const text = formatSeparation(sep);
  assert.match(text, /sprite/);
  assert.match(text, /LD I target/);
});
