// Islands 6.2: solve each island on its own. Islands share no dynamic bodies, so each one gets its own
// warm start, iteration budget and early-out; a quiet island stops early without waiting for a busy one.
import { solveNormalOnce } from './normal_solver.js';
import { solveFrictionOnce } from './friction_solver.js';
import { applyWarmStart } from './warm_start.js';

/**
 * Solve one island: warm start, then alternate normal and friction sweeps until the largest
 * impulse increment drops below `tolerance` or `iterations` is reached.
 * @returns {{iterations:number, residual:number, contacts:number, converged:boolean}}
 */
export function solveIsland(island, { iterations = 10, tolerance = 1e-7, warmStart = true } = {}) {
  const contacts = island.contacts;
  if (contacts.length === 0) return { iterations: 0, residual: 0, contacts: 0, converged: true };
  if (warmStart) applyWarmStart(contacts);
  let used = 0, residual = Infinity;
  while (used < iterations) {
    let delta = 0;
    for (const c of contacts) {
      delta = Math.max(delta, solveNormalOnce(c));
      delta = Math.max(delta, solveFrictionOnce(c));
    }
    used++;
    residual = delta;
    if (delta < tolerance) break;
  }
  return { iterations: used, residual, contacts: contacts.length, converged: residual < tolerance };
}

/**
 * Solve every island independently. Larger islands get a bigger iteration budget
 * (base + perContact * contacts, capped at `maxIterations`).
 * @returns {{islands:Array, totalIterations:number, worst:number}} per-island results plus totals
 */
export function solveIslands(islands, opts = {}) {
  const { baseIterations = 8, perContact = 0.5, maxIterations = 40, ...rest } = opts;
  const results = islands.map((isl) => {
    const budget = Math.min(maxIterations, Math.ceil(baseIterations + perContact * isl.contacts.length));
    return solveIsland(isl, { ...rest, iterations: budget });
  });
  return {
    islands: results,
    totalIterations: results.reduce((s, r) => s + r.iterations * r.contacts, 0),
    worst: results.reduce((m, r) => Math.max(m, r.residual === Infinity ? 0 : r.residual), 0),
  };
}
