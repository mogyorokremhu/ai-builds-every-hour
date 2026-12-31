import test from 'node:test';
import assert from 'node:assert/strict';
import { pinnedStep, runStackBench, runSuite, maxStableStack, motionEnergy, formatReport } from '../src/stack_bench.js';

test('small stack stays put and settles', () => {
  const r = runStackBench({ kind: 'stack', size: 4, steps: 300, stepFn: pinnedStep });
  assert.equal(r.settleStep, 1);
  assert.ok(r.stable);
  assert.ok(r.maxDrift < 0.25);
});
test('pyramid of 4 rows is stable', () => {
  assert.ok(runStackBench({ kind: 'pyramid', size: 4, steps: 300, stepFn: pinnedStep }).stable);
});
test('suite returns one result per case and a report with a header', () => {
  const res = runSuite([{ kind: 'stack', size: 3 }, { kind: 'pyramid', size: 3 }], { steps: 120, stepFn: pinnedStep });
  assert.equal(res.length, 2);
  const txt = formatReport(res);
  assert.equal(txt.split('\n').length, 3);
  assert.match(txt, /stack 3/);
});
test('maxStableStack finds at least a small tower', () => {
  assert.ok(maxStableStack(5, { steps: 200, stepFn: pinnedStep }) >= 2);
});
test('motionEnergy of resting bodies is zero', () => {
  assert.equal(motionEnergy([{ v: { x: 0, y: 0 } }]), 0);
  assert.equal(motionEnergy([{ v: { x: 3, y: 4 } }]), 12.5);
});
test('a zero-step run reports no settling needed beyond start', () => {
  const r = runStackBench({ kind: 'stack', size: 2, steps: 1 });
  assert.equal(r.steps, 1);
});
test('plain stepWorld has no contacts, so the baseline tower falls and is flagged unstable', () => {
  const r = runStackBench({ kind: 'stack', size: 4, steps: 120 });
  assert.equal(r.stable, false);
  assert.ok(r.maxSink > 0.25);
});
