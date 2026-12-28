// Solver stats + iteration tuning 5.7: measure how a solve went and pick an iteration count
// that is just enough. Works with solveNormalOnce / solveFrictionOnce style "one sweep" functions.
import { solveNormalOnce } from './normal_solver.js';
import { solveFrictionOnce } from './friction_solver.js';

/** Fresh stats object. */
export function createStats() {
  return { steps: 0, contacts: 0, points: 0, sweeps: 0, maxSweeps: 0, residuals: [], converged: 0 };
}

/**
 * Run up to `maxIterations` normal+friction sweeps, recording the residual (largest impulse
 * increment) of each sweep. Stops early once residual < tolerance.
 * @returns {{sweeps:number, residuals:number[], converged:boolean}}
 */
export function solveWithStats(contacts, maxIterations = 10, tolerance = 1e-6, stats = null) {
  const residuals = [];
  let converged = false;
  for (let i = 0; i < maxIterations; i++) {
    let r = 0;
    for (const c of contacts) r = Math.max(r, solveNormalOnce(c), solveFrictionOnce(c));
    residuals.push(r);
    if (r < tolerance) { converged = true; break; }
  }
  if (stats) {
    stats.steps++;
    stats.contacts += contacts.length;
    stats.points += contacts.reduce((s, c) => s + c.points.length, 0);
    stats.sweeps += residuals.length;
    stats.maxSweeps = Math.max(stats.maxSweeps, residuals.length);
    stats.residuals = residuals;
    if (converged) stats.converged++;
  }
  return { sweeps: residuals.length, residuals, converged };
}

/** Average sweeps per step, or 0 before any step. */
export function averageSweeps(stats) {
  return stats.steps ? stats.sweeps / stats.steps : 0;
}

/**
 * Estimate geometric convergence rate from a residual history (mean ratio r[i+1]/r[i]).
 * Returns NaN with fewer than two positive residuals.
 */
export function convergenceRate(residuals) {
  const ratios = [];
  for (let i = 0; i + 1 < residuals.length; i++) if (residuals[i] > 0) ratios.push(residuals[i + 1] / residuals[i]);
  return ratios.length ? ratios.reduce((a, b) => a + b, 0) / ratios.length : NaN;
}

/**
 * Predict sweeps needed to reach `tolerance` from the first residual at the observed rate.
 * Clamped to [min, max]; falls back to `max` when the rate is >= 1 or unknown.
 */
export function suggestIterations(residuals, tolerance = 1e-4, min = 4, max = 30) {
  const rate = convergenceRate(residuals);
  if (!(rate > 0 && rate < 1) || !(residuals[0] > tolerance)) return Math.min(Math.max(min, residuals.length), max);
  const n = Math.ceil(Math.log(tolerance / residuals[0]) / Math.log(rate));
  return Math.min(Math.max(n, min), max);
}

/**
 * Adaptive iteration controller: nudges the iteration budget up when solves hit the cap without
 * converging and down when they finish well under it.
 */
export function createIterationTuner({ min = 4, max = 30, start = 10 } = {}) {
  let iterations = start;
  return {
    get iterations() { return iterations; },
    report(result) {
      if (!result.converged && result.sweeps >= iterations) iterations = Math.min(max, iterations + 1);
      else if (result.sweeps <= iterations / 2) iterations = Math.max(min, iterations - 1);
      return iterations;
    },
  };
}
