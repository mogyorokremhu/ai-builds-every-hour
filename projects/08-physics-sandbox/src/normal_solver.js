// Sequential impulse normal solver 5.2: iteratively resolves relative normal velocity at each contact
// point, clamping the ACCUMULATED impulse (not each increment) so contacts can push but never pull.
import { cross, dot } from './vec2.js';
import { pointVelocity } from './contact_constraint.js';

/** Apply impulse P at lever arms to a pair of bodies (A receives -P, B receives +P). */
export function applyPairImpulse(bodyA, bodyB, rA, rB, P) {
  bodyA.v.x -= bodyA.invMass * P.x;
  bodyA.v.y -= bodyA.invMass * P.y;
  bodyA.w -= bodyA.invInertia * cross(rA, P);
  bodyB.v.x += bodyB.invMass * P.x;
  bodyB.v.y += bodyB.invMass * P.y;
  bodyB.w += bodyB.invInertia * cross(rB, P);
}

/**
 * Solve one pass over the normal constraints of a single contact.
 * Optional per-point `bias` (target extra separating velocity, e.g. restitution/Baumgarte later).
 * @returns the largest absolute impulse increment applied (useful as a convergence measure).
 */
export function solveNormalOnce(contact) {
  const { bodyA, bodyB, normal: n } = contact;
  let maxDelta = 0;
  for (const p of contact.points) {
    const vA = pointVelocity(bodyA, p.rA), vB = pointVelocity(bodyB, p.rB);
    const vn = dot({ x: vB.x - vA.x, y: vB.y - vA.y }, n);
    let lambda = -p.normalMass * (vn - (p.bias ?? 0));
    const old = p.normalImpulse;
    p.normalImpulse = Math.max(old + lambda, 0); // accumulated clamping
    lambda = p.normalImpulse - old;
    applyPairImpulse(bodyA, bodyB, p.rA, p.rB, { x: n.x * lambda, y: n.y * lambda });
    maxDelta = Math.max(maxDelta, Math.abs(lambda));
  }
  return maxDelta;
}

/** Run `iterations` Gauss-Seidel sweeps over a list of contacts; stops early when converged. */
export function solveNormals(contacts, iterations = 10, tolerance = 1e-9) {
  let used = 0;
  for (let i = 0; i < iterations; i++) {
    let delta = 0;
    for (const c of contacts) delta = Math.max(delta, solveNormalOnce(c));
    used++;
    if (delta < tolerance) break;
  }
  return used;
}
