// Coulomb friction 5.3: tangent impulses clamped to a cone |Ft| <= mu * Fn, with combined friction.
import { dot } from './vec2.js';
import { pointVelocity } from './contact_constraint.js';
import { applyPairImpulse } from './normal_solver.js';

/** Combine two friction coefficients: geometric mean (zero on either side means frictionless). */
export function combineFriction(a, b) {
  return Math.sqrt(Math.max(a, 0) * Math.max(b, 0));
}

/** Friction coefficient of a body: `friction` property, else its first shape's, else the default. */
export function bodyFriction(body, fallback = 0.5) {
  if (typeof body.friction === 'number') return body.friction;
  const s = body.shapes && body.shapes[0];
  return s && typeof s.friction === 'number' ? s.friction : fallback;
}

/** Set contact.friction from the two bodies (call once after building the constraint). */
export function setContactFriction(contact) {
  contact.friction = combineFriction(bodyFriction(contact.bodyA), bodyFriction(contact.bodyB));
  return contact.friction;
}

/**
 * One tangent pass over a contact. Each point's accumulated tangent impulse is clamped to
 * +/- friction * normalImpulse, so run it AFTER the normal pass of the same iteration.
 * @returns the largest absolute tangent impulse increment.
 */
export function solveFrictionOnce(contact) {
  const { bodyA, bodyB, tangent: t } = contact;
  const mu = contact.friction ?? 0.5;
  let maxDelta = 0;
  for (const p of contact.points) {
    const vA = pointVelocity(bodyA, p.rA), vB = pointVelocity(bodyB, p.rB);
    const vt = dot({ x: vB.x - vA.x, y: vB.y - vA.y }, t);
    let lambda = -p.tangentMass * vt;
    const maxF = mu * p.normalImpulse;
    const old = p.tangentImpulse;
    p.tangentImpulse = Math.min(Math.max(old + lambda, -maxF), maxF);
    lambda = p.tangentImpulse - old;
    applyPairImpulse(bodyA, bodyB, p.rA, p.rB, { x: t.x * lambda, y: t.y * lambda });
    maxDelta = Math.max(maxDelta, Math.abs(lambda));
  }
  return maxDelta;
}
