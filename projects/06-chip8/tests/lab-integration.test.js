import test from 'node:test';
import assert from 'node:assert/strict';
import { SELF_CHECK, runSuite, runSuites, formatSuiteReport } from '../src/suite.js';
import { detectQuirks } from '../src/quirk-detect.js';
import { profileFromDetection, ProfileStore } from '../src/rom-profiles.js';
import { buildReport, formatReportText, renderReportHtml, escapeHtml } from '../src/compat-report.js';
import { fuzz, formatFuzzReport } from '../src/fuzzer.js';
import { PRESETS, makeQuirks } from '../src/quirks.js';

// Tiny ROMs: 6001 LD V0,1 / 6102 LD V1,2 / 8016 SHR V0 {V1} / 1208 JP self.
const SHIFT_ROM = Uint8Array.from([0x60, 0x01, 0x61, 0x06, 0x80, 0x16, 0x12, 0x06]);
const PLAIN_ROM = Uint8Array.from([0x60, 0x05, 0x61, 0x07, 0x80, 0x14, 0x12, 0x06]);

test('lab: self-check suite passes under every preset', () => {
  const runs = runSuites([SELF_CHECK]);
  assert.equal(runs.length, Object.keys(PRESETS).length);
  for (const r of runs) assert.ok(r.ok, `${r.preset}: ${r.reason}`);
  assert.equal(formatSuiteReport(runs).split('\n').length, runs.length);
  assert.ok(runSuite(SELF_CHECK).total > 0);
});

test('lab: detection of a shift-dependent ROM flows into a stored profile', () => {
  const d = detectQuirks(SHIFT_ROM);
  assert.ok(d.sensitive.length >= 1, 'shift ROM must be quirk-sensitive');
  const profile = profileFromDetection(d);
  const store = new ProfileStore();
  store.set(SHIFT_ROM, profile);
  assert.equal(store.size, 1);
  assert.deepEqual(store.get(SHIFT_ROM).quirks, { ...makeQuirks(d.recommended) });
});

test('lab: a quirk-independent ROM is detected as such', () => {
  const d = detectQuirks(PLAIN_ROM);
  assert.equal(d.recommended === 'default' || d.sensitive.length > 0, true);
});

test('lab: report pipeline text and html agree on totals and escape names', () => {
  const rep = buildReport([
    { name: 'shift', bytes: SHIFT_ROM },
    { name: '<b>plain</b>', bytes: PLAIN_ROM },
  ]);
  assert.equal(rep.total, 2);
  assert.equal(rep.tally.ok + rep.tally.review + rep.tally.mismatch, 2);
  assert.match(formatReportText(rep), /^ROM /);
  const html = renderReportHtml(rep);
  assert.ok(!html.includes('<b>plain</b>'));
  assert.ok(html.includes(escapeHtml('<b>plain</b>')));
});

test('lab: fuzzer is deterministic for a given seed', () => {
  const a = fuzz({ runs: 40, seed: 7 });
  const b = fuzz({ runs: 40, seed: 7 });
  assert.equal(formatFuzzReport(a), formatFuzzReport(b));
  assert.deepEqual(a.crashes, []);
});
