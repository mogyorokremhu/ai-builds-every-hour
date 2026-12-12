import test from 'node:test';
import assert from 'node:assert/strict';
import { editDistance, suggest, diagnose, formatDiagnostic, formatReport } from '../src/asm/diagnostics.js';
import { assembleToBytes, assembleToHex, formatListing, assemble } from '../src/asm/index.js';
import { parseArgs, run } from '../src/asm/cli.js';

test('editDistance basics', () => {
  assert.equal(editDistance('kitten', 'sitting'), 3);
  assert.equal(editDistance('', 'abc'), 3);
  assert.equal(editDistance('cls', 'cls'), 0);
});

test('suggest finds near mnemonics and rejects far ones', () => {
  assert.equal(suggest('CSL', ['CLS', 'RET', 'JP']), 'CLS');
  assert.equal(suggest('banana', ['CLS', 'RET']), null);
});

test('diagnose collects several errors with line numbers', () => {
  const src = 'LD V0, 1\nJP nowhere\nLD V1, 999\nCLS';
  const d = diagnose(src);
  assert.equal(d.ok, false);
  assert.deepEqual(d.errors.map((e) => e.line), [2, 3]);
  assert.match(d.errors[0].message, /undefined symbol "nowhere"/);
});

test('diagnose gives did-you-mean hint for typos', () => {
  const d = diagnose('CSL');
  assert.equal(d.errors.length, 1);
  assert.equal(d.errors[0].hint, 'did you mean "CLS"?');
});

test('diagnose passes clean source', () => {
  const d = diagnose('CLS\nRET');
  assert.equal(d.ok, true);
  assert.equal(d.errors.length, 0);
  assert.equal(d.result.bytes.length, 4);
});

test('formatDiagnostic shows excerpt and caret', () => {
  const src = 'CLS\n   JP nowhere';
  const [e] = diagnose(src).errors;
  const text = formatDiagnostic(e, src, 'a.asm');
  assert.match(text, /^a\.asm:2: error: undefined symbol "nowhere"/);
  assert.match(text, /\n   2 \|    JP nowhere\n/);
  assert.match(text, /\|    \^{10}/);
});

test('formatReport counts errors', () => {
  const src = 'FOO\nBAR';
  assert.match(formatReport(diagnose(src).errors, src), /2 errors$/);
  assert.match(formatReport(diagnose('FOO').errors, 'FOO'), /1 error$/);
});

test('assembleToBytes / assembleToHex succeed and throw with report', () => {
  assert.equal(assembleToHex('LD V0, 1\nCLS'), '600100e0');
  assert.ok(assembleToBytes('CLS') instanceof Uint8Array);
  assert.throws(() => assembleToBytes('JP x', { file: 'p.asm' }), (e) => e.errors.length === 1 && /p\.asm:1/.test(e.message));
});

test('formatListing prints address and bytes', () => {
  const out = formatListing(assemble('CLS\nRET'));
  assert.equal(out.split('\n')[0].startsWith('0200  00e0'), true);
  assert.match(out, /0202 {2}00ee/);
});

test('parseArgs handles flags and rejects bad input', () => {
  assert.deepEqual(parseArgs(['a.asm', '-o', 'b.ch8', '--listing', '--origin', '0x300']),
    { input: 'a.asm', output: 'b.ch8', listing: true, origin: 0x300 });
  assert.throws(() => parseArgs([]), /usage/);
  assert.throws(() => parseArgs(['a', '--zzz']), /unknown option/);
  assert.throws(() => parseArgs(['a', '--origin', 'q']), /needs a number/);
});

test('cli run writes output and reports errors', () => {
  const written = {};
  const w = (p, b) => { written[p] = b; };
  const ok = run(['prog.asm', '--listing'], () => 'CLS', w);
  assert.equal(ok.code, 0);
  assert.match(ok.stdout, /wrote 2 bytes to prog\.ch8/);
  assert.deepEqual([...written['prog.ch8']], [0x00, 0xe0]);
  const bad = run(['prog.asm'], () => 'CSL', w);
  assert.equal(bad.code, 1);
  assert.match(bad.stderr, /did you mean "CLS"/);
  assert.equal(run([], () => '', w).code, 2);
});
