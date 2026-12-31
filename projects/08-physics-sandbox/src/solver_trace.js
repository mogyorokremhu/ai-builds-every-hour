// Step-by-step solver trace (17.6): run the normal solver one contact at a time and record every step,
// so a debugger UI can scrub through the Gauss-Seidel sweeps.
import { dot } from './vec2.js';
import { pointVelocity } from './contact_constraint.js';
import { solveNormalOnce } from './normal_solver.js';

/** Relative normal velocity at one contact point. */
function relNormalVel(c, p) {
  const vA = pointVelocity(c.bodyA, p.rA), vB = pointVelocity(c.bodyB, p.rB);
  return dot({ x: vB.x - vA.x, y: vB.y - vA.y }, c.normal);
}

/**
 * Solve `contacts` for `iterations` sweeps, recording one step per (iteration, contact).
 * Each step: { iteration, contact, before, after, delta, impulses } where before/after are the
 * per-point relative normal velocities and impulses the accumulated impulses after the step.
 * Stops early (like solveNormals) when a full sweep changes nothing above `tolerance`.
 */
export function traceSolve(contacts, iterations = 10, tolerance = 1e-9) {
  const steps = [];
  let sweeps = 0;
  for (let it = 0; it < iterations; it++) {
    let sweepDelta = 0;
    contacts.forEach((c, ci) => {
      const before = c.points.map((p) => relNormalVel(c, p));
      const delta = solveNormalOnce(c);
      const after = c.points.map((p) => relNormalVel(c, p));
      steps.push({ iteration: it, contact: ci, before, after, delta, impulses: c.points.map((p) => p.normalImpulse) });
      sweepDelta = Math.max(sweepDelta, delta);
    });
    sweeps++;
    if (sweepDelta < tolerance) break;
  }
  return { steps, sweeps, converged: steps.length ? steps[steps.length - 1].delta < tolerance : true };
}

/** Per-sweep convergence curve: max impulse delta of each iteration. */
export function convergenceCurve(trace) {
  const out = [];
  for (const s of trace.steps) out[s.iteration] = Math.max(out[s.iteration] ?? 0, s.delta);
  return out;
}

/** One printable line per step. */
export function formatStep(s) {
  const f = (a) => a.map((x) => x.toFixed(4)).join(', ');
  return `it ${s.iteration} c${s.contact}: vn [${f(s.before)}] -> [${f(s.after)}]  d=${s.delta.toExponential(2)}  P=[${f(s.impulses)}]`;
}

/** Stepper over a trace: next()/prev()/seek(i) returning the current step (or null before the first). */
export function createStepper(trace) {
  let i = -1;
  return {
    get index() { return i; },
    get length() { return trace.steps.length; },
    current: () => (i >= 0 ? trace.steps[i] : null),
    next() { if (i < trace.steps.length - 1) i++; return this.current(); },
    prev() { if (i >= 0) i--; return this.current(); },
    seek(k) { i = Math.max(-1, Math.min(trace.steps.length - 1, k)); return this.current(); },
  };
}
