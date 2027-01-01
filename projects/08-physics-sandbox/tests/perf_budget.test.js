import test from 'node:test';
import assert from 'node:assert/strict';
import { checkBudget, runBudgets, pinHashes, findRegressions, budgetReport } from '../src/perf_budget.js';

const fakeNow = (perStep) => { let t = 0; return { now: () => t, stepFn: () => { t += perStep; } }; };
const small = [{ name: 'rain', count: 20, steps: 10, msPerStep: 2, hash: null }];

test('checkBudget passes within slack and fails beyond it', () => {
  const e = { name: 'rain', count: 1, msPerStep: 2, hash: null };
  assert.ok(checkBudget(e, { ms: 50, steps: 10, hash: 'a' }, 3).ok);
  const bad = checkBudget(e, { ms: 100, steps: 10, hash: 'a' }, 3);
  assert.ok(!bad.ok);
  assert.match(bad.reasons[0], /slow/);
});

test('checkBudget flags hash mismatch', () => {
  const r = checkBudget({ name: 'x', count: 1, msPerStep: 5, hash: 'aaa' }, { ms: 1, steps: 1, hash: 'bbb' });
  assert.ok(!r.ok);
  assert.match(r.reasons[0], /hash changed/);
});

test('runBudgets uses the injected clock', () => {
  const c = fakeNow(1);
  assert.ok(runBudgets(small, { ...c }).every((r) => r.ok));
  const slow = fakeNow(20);
  assert.ok(runBudgets(small, { ...slow }).some((r) => !r.ok));
});

test('pinHashes makes a later run pass and is deterministic', async () => {
  const pinned = pinHashes(small);
  assert.ok(pinned[0].hash);
  let t = 0;
  const realStep = (await import('../src/world.js')).stepWorld;
  const opts = { now: () => t, stepFn: (w, dt) => { realStep(w, dt); t += 1; } };
  assert.ok(runBudgets(pinned, opts).every((r) => r.ok));
  assert.equal(pinHashes(small)[0].hash, pinned[0].hash);
});

test('findRegressions and budgetReport', () => {
  const base = [{ name: 'a', count: 1, msPerStep: 1 }, { name: 'b', count: 1, msPerStep: 2 }];
  const cur = [{ name: 'a', count: 1, msPerStep: 1.1 }, { name: 'b', count: 1, msPerStep: 3 }];
  const reg = findRegressions(base, cur, 0.25);
  assert.deepEqual(reg.map((r) => r.name), ['b']);
  const rep = budgetReport([{ name: 'a', count: 1, ok: false, reasons: ['slow'], msPerStep: 3 }]);
  assert.ok(!rep.ok);
  assert.match(rep.lines[0], /FAIL/);
});
