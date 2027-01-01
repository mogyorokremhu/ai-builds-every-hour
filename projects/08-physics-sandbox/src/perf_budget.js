// Phase 18.6: performance regression check with budgets. Each (scene, count) has a time budget per step and an
// expected final-state hash. A run fails if it is slower than budget * slack (timing regression) or if the hash
// differs (an "optimisation" changed behaviour). Clock and step function are injectable for deterministic tests.
import { runBench } from './bench_scenes.js';

/** Default budgets in ms per step on a reference machine; `slack` multiplies them to tolerate slower CI hosts. */
export const DEFAULT_BUDGETS = [
  { name: 'rain', count: 200, steps: 60, msPerStep: 6, hash: null },
  { name: 'grid', count: 200, steps: 60, msPerStep: 6, hash: null },
  { name: 'scatter', count: 200, steps: 60, msPerStep: 6, hash: null },
];

/** Check one budget entry against a bench result. Returns { ok, reasons[], msPerStep }. */
export function checkBudget(entry, result, slack = 3) {
  const msPerStep = result.ms / result.steps;
  const reasons = [];
  const limit = entry.msPerStep * slack;
  if (msPerStep > limit) reasons.push(`slow: ${msPerStep.toFixed(2)} ms/step > ${limit.toFixed(2)} (budget ${entry.msPerStep} x${slack})`);
  if (entry.hash && entry.hash !== result.hash) reasons.push(`hash changed: ${result.hash} != ${entry.hash}`);
  return { name: entry.name, count: entry.count, ok: reasons.length === 0, reasons, msPerStep };
}

/** Run every budget entry and check it. */
export function runBudgets(budgets = DEFAULT_BUDGETS, { slack = 3, seed = 1, ...opts } = {}) {
  return budgets.map((e) => checkBudget(e, runBench(e.name, { count: e.count, steps: e.steps, seed, ...opts }), slack));
}

/** Record the current hashes into a copy of the budget list (used to pin behaviour after an intended change). */
export function pinHashes(budgets = DEFAULT_BUDGETS, opts = {}) {
  return budgets.map((e) => ({ ...e, hash: runBench(e.name, { count: e.count, steps: e.steps, seed: opts.seed ?? 1, ...opts }).hash }));
}

/** Compare two result lists (baseline vs current) and list entries that got slower than `tolerance` (0.25 = +25%). */
export function findRegressions(baseline, current, tolerance = 0.25) {
  const key = (r) => `${r.name}:${r.count}`;
  const base = new Map(baseline.map((r) => [key(r), r]));
  const out = [];
  for (const c of current) {
    const b = base.get(key(c));
    if (!b || b.msPerStep <= 0) continue;
    const ratio = c.msPerStep / b.msPerStep;
    if (ratio > 1 + tolerance) out.push({ name: c.name, count: c.count, ratio });
  }
  return out;
}

/** Summary lines plus an overall pass flag. */
export function budgetReport(results) {
  const lines = results.map((r) => `${r.ok ? 'PASS' : 'FAIL'} ${r.name.padEnd(8)} n=${String(r.count).padStart(5)} ${r.msPerStep.toFixed(2)} ms/step${r.reasons.length ? ' — ' + r.reasons.join('; ') : ''}`);
  return { ok: results.every((r) => r.ok), lines };
}
