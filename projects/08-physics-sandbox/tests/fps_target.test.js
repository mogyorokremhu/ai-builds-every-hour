import test from 'node:test';
import assert from 'node:assert/strict';
import { percentile, measureFps, findMaxBodies, reachesTarget, fpsRow, FRAME_BUDGET_MS } from '../src/fps_target.js';

// A fake world step whose cost grows with body count: 0.02 ms per body, driven by an injected clock.
function fakeClock() {
  let t = 0, cost = 0;
  return { now: () => t, stepFn: (w) => { t += w.bodies.length * 0.02; }, cost: () => cost };
}

test('percentile interpolates', () => {
  assert.equal(percentile([1, 2, 3, 4, 5], 50), 3);
  assert.equal(percentile([1, 2, 3, 4], 100), 4);
  assert.equal(percentile([], 90), 0);
});

test('measureFps passes when under budget and fails over it', () => {
  const c = fakeClock();
  const ok = measureFps('rain', 100, { steps: 10, now: c.now, stepFn: c.stepFn });
  assert.ok(ok.pass);
  assert.ok(Math.abs(ok.mean - 2.02) < 1e-9);
  const bad = measureFps('rain', 1000, { steps: 10, now: c.now, stepFn: c.stepFn });
  assert.equal(bad.pass, false);
  assert.equal(bad.budget, FRAME_BUDGET_MS);
});

test('findMaxBodies bisects to the budget edge', () => {
  const c = fakeClock();
  const r = findMaxBodies('grid', { steps: 5, now: c.now, stepFn: c.stepFn, resolution: 10 });
  // budget 16.67ms / 0.02 = ~833 bodies (+1 ground)
  assert.ok(r.max > 800 && r.max <= 833, String(r.max));
  assert.equal(r.capped, false);
});

test('findMaxBodies reports a cap when everything passes', () => {
  const r = findMaxBodies('rain', { steps: 3, limit: 500, now: () => 0, stepFn: () => {} });
  assert.equal(r.capped, true);
});

test('real 1000-body run produces a well-formed report row', () => {
  const r = reachesTarget('rain', 1000, { steps: 2, warmup: 0 });
  assert.equal(r.count, 1000);
  assert.match(fpsRow(r), /rain\s+n= 1000 .*(PASS|FAIL)/);
});
