import { test } from 'node:test';
import assert from 'node:assert/strict';
import { timeEngine, runSuite, textReport, markdownReport, jsonReport, compareToBaseline, builtinSuiteRoms } from '../src/bench-suite.js';

// 6001 7101 1202: V0=1, V1+=1 loop (jumps back to 0x202)
const LOOP = new Uint8Array([0x60, 0x01, 0x71, 0x01, 0x12, 0x02]);
const BAD = new Uint8Array([0x60, 0x01, 0xff, 0xff]);
const clock = (step) => { let t = 0; return () => { const v = t; t += step; return v; }; };

test('timeEngine runs both engines to the cycle budget', () => {
  for (const e of ['plain', 'cached']) {
    const r = timeEngine(LOOP, e, 500, clock(5));
    assert.equal(r.ran, 500);
    assert.equal(r.ips, 100000);
  }
  assert.ok(timeEngine(LOOP, 'cached', 500).hitRate > 0.9);
  assert.equal(timeEngine(LOOP, 'plain', 10).hitRate, null);
  assert.throws(() => timeEngine(LOOP, 'jit', 10), RangeError);
});

test('crashing ROM reports what it executed', () => {
  assert.equal(timeEngine(BAD, 'plain', 50, clock(1)).ran, 1);
});

test('suite with a fake clock is deterministic and speedup is 1', () => {
  const res = runSuite([{ name: 'loop', bytes: LOOP }, { name: 'bad', bytes: BAD }], { cycles: 100, rounds: 2, now: clock(1) });
  assert.equal(res.rows.length, 2);
  assert.equal(res.rows[0].speedup, 1);
  assert.ok(Math.abs(res.geomeanSpeedup - 1) < 1e-9);
  assert.throws(() => runSuite([], { cycles: 0 }), RangeError);
});

test('reports contain every ROM and parse back', () => {
  const res = runSuite([{ name: 'loop', bytes: LOOP }], { cycles: 100, rounds: 1, now: clock(1) });
  assert.match(textReport(res), /loop\s+100k/);
  assert.match(markdownReport(res), /\| loop \| 6 \|/);
  const j = JSON.parse(jsonReport(res));
  assert.equal(j.rows[0].name, 'loop');
  assert.equal(j.rows[0].cachedIps, 100000);
});

test('baseline comparison flags regressions, additions and removals', () => {
  const res = runSuite([{ name: 'a', bytes: LOOP }, { name: 'c', bytes: LOOP }], { cycles: 100, rounds: 1, now: clock(1) });
  const base = { rows: [{ name: 'a', cachedIps: 200000 }, { name: 'b', cachedIps: 1 }] };
  const cmp = compareToBaseline(res, base);
  assert.deepEqual(cmp.regressions, ['a']);
  assert.deepEqual(cmp.added, ['c']);
  assert.deepEqual(cmp.removed, ['b']);
});

test('real built-in ROMs benchmark on both engines', () => {
  const res = runSuite(builtinSuiteRoms().slice(0, 3), { cycles: 3000, rounds: 1 });
  for (const r of res.rows) assert.ok(r.plain.ips > 0 && r.cached.ips > 0);
});
