// Restitution 5.4: bounce targets for contact points, applied only above a velocity threshold.
// Call prepareRestitution once after building the constraint; the normal solver then aims for
// vn >= bias instead of vn >= 0 (see solveRestitutionOnce).
import { pointVelocity } from './contact_constraint.js';
import { applyPairImpulse } from './normal_solver.js';
import { dot } from './vec2.js';

/** Combine restitution of two bodies: the larger one wins (a bouncy ball bounces off anything). */
export function combineRestitution(a, b) {
  return Math.max(a, b, 0);
}

/** Restitution of a body: `restitution` property, else first shape's, else fallback. */
export function bodyRestitution(body, fallback = 0) {
  if (typeof body.restitution === 'number') return body.restitution;
  const s = body.shapes && body.shapes[0];
  return s && typeof s.restitution === 'number' ? s.restitution : fallback;
}

/**
 * Set contact.restitution and per-point `bounce` targets: -e * relVelN when the pre-solve closing
 * speed exceeds `threshold`, otherwise 0 (resting contacts must not jitter).
 */
export function prepareRestitution(contact, threshold = 1) {
  contact.restitution = combineRestitution(bodyRestitution(contact.bodyA), bodyRestitution(contact.bodyB));
  for (const p of contact.points) {
    p.bounce = p.relVelN < -threshold ? -contact.restitution * p.relVelN : 0;
  }
  return contact.restitution;
}

/**
 * One restitution pass: push each point's normal velocity up to its bounce target, with the
 * accumulated normal impulse kept non-negative. Run after the normal iterations converge.
 * @returns largest absolute impulse increment.
 */
export function solveRestitutionOnce(contact) {
  const { bodyA, bodyB, normal: n } = contact;
  let maxDelta = 0;
  for (const p of contact.points) {
    if (!p.bounce) continue;
    const vA = pointVelocity(bodyA, p.rA), vB = pointVelocity(bodyB, p.rB);
    const vn = dot({ x: vB.x - vA.x, y: vB.y - vA.y }, n);
    let lambda = p.normalMass * (p.bounce - vn);
    const old = p.normalImpulse;
    p.normalImpulse = Math.max(old + lambda, 0);
    lambda = p.normalImpulse - old;
    applyPairImpulse(bodyA, bodyB, p.rA, p.rB, { x: n.x * lambda, y: n.y * lambda });
    maxDelta = Math.max(maxDelta, Math.abs(lambda));
  }
  return maxDelta;
}
