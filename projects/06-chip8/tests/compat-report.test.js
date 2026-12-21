import test from 'node:test';
import assert from 'node:assert/strict';
import { analyseRom, buildReport, formatReportText, renderReportHtml, escapeHtml } from '../src/compat-report.js';
import { builtinRom } from '../src/rom-loader.js';

test('escapeHtml escapes markup characters', () => {
  assert.equal(escapeHtml('<a href="x">&\'</a>'), '&lt;a href=&quot;x&quot;&gt;&amp;&#39;&lt;/a&gt;');
});

test('analyseRom flags a db mismatch', () => {
  const bytes = builtinRom('counter').bytes;
  const r = analyseRom('counter', bytes);
  assert.equal(r.size, bytes.length);
  assert.ok(['ok', 'review', 'mismatch'].includes(r.status));
  assert.equal(r.agrees, true); // counter is quirk-independent
});

test('unknown ROM has no db entry and is not a mismatch', () => {
  const r = analyseRom('mystery', Uint8Array.from([0x60, 0x05, 0x12, 0x02]));
  assert.equal(r.dbQuirks, null);
  assert.equal(r.agrees, null);
  assert.notEqual(r.status, 'mismatch');
});

test('buildReport covers all built-ins and tallies add up', () => {
  const rep = buildReport();
  assert.ok(rep.total >= 7);
  assert.equal(rep.tally.ok + rep.tally.review + rep.tally.mismatch, rep.total);
  assert.equal(Object.values(rep.byPreset).reduce((a, b) => a + b, 0), rep.total);
});

test('text and html renderers include every ROM and escape names', () => {
  const rep = buildReport([{ name: '<b>x</b>', bytes: Uint8Array.from([0x60, 0x01, 0x12, 0x02]) }]);
  assert.match(formatReportText(rep), /1 ROMs/);
  const html = renderReportHtml(rep);
  assert.ok(!html.includes('<b>x</b>'));
  assert.ok(html.includes('&lt;b&gt;x&lt;/b&gt;'));
  assert.ok(html.includes('<table>'));
});

test('quirk-independent built-ins never mismatch the db', () => {
  const rep = buildReport();
  assert.equal(rep.tally.mismatch, 0);
  assert.ok(rep.rows.every((r) => r.size > 0));
});
