import test from 'node:test';
import assert from 'node:assert/strict';
import { SELF_CHECK, RESULT_BASE, defineSuite, runSuite, runSuites, formatSuiteReport } from '../src/suite.js';

test('self-check suite passes under every preset', () => {
  for (const r of runSuites()) {
    assert.equal(r.reason, 'halt', r.preset);
    assert.deepEqual(r.results.filter((x) => !x.ok), [], r.preset);
    assert.equal(r.ok, true);
  }
});

test('quirk-sensitive tests really differ between presets', () => {
  const actual = (preset, name) => runSuite(SELF_CHECK, preset).results.find((t) => t.name === name).actual;
  assert.equal(actual('cosmac', 'shr shifts Vy (cosmac)'), true);
  assert.equal(actual('modern', 'shr shifts Vy (cosmac)'), false);
  assert.equal(actual('superchip', 'Bnnn jumps with Vx'), true);
  assert.equal(actual('default', 'Bnnn jumps with Vx'), false);
  assert.equal(actual('modern', 'sprites wrap at the edge'), true);
  assert.equal(actual('default', 'sprites wrap at the edge'), false);
  assert.equal(actual('cosmac', 'Fx55 leaves I unchanged'), false);
  assert.equal(actual('modern', 'Fx55 leaves I unchanged'), true);
});

test('a custom quirk object is accepted', () => {
  const r = runSuite(SELF_CHECK, { shiftUsesVy: false, wrapSprites: true });
  assert.equal(r.preset, 'custom');
  assert.equal(r.ok, true);
});

test('a wrong expectation is reported as a failure', () => {
  const bad = defineSuite({ ...SELF_CHECK, tests: SELF_CHECK.tests.map((t) => ({ ...t, expected: () => false })) });
  const r = runSuite(bad, 'default');
  assert.equal(r.ok, false);
  assert.ok(r.passed < r.total);
});

test('a ROM that never halts reports its end reason', () => {
  const loop = defineSuite({ name: 'spin', rom: Uint8Array.from([0x70, 0x01, 0x12, 0x00]), tests: [{ name: 'x' }], maxCycles: 50 });
  const r = runSuite(loop);
  assert.equal(r.reason, 'limit');
  assert.equal(r.ok, false);
});

test('defineSuite validates and defaults', () => {
  assert.throws(() => defineSuite({ name: 'x' }), TypeError);
  assert.equal(SELF_CHECK.resultBase, RESULT_BASE);
});

test('formatSuiteReport lists one line per run', () => {
  const text = formatSuiteReport(runSuites());
  assert.equal(text.split('\n').length, 4);
  assert.match(text, /PASS self-check\s+cosmac\s+11\/11/);
});
