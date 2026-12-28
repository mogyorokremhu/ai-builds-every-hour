// Contact constraint setup 5.1: turn a manifold between two bodies into solver-ready data.
// For each manifold point we store the lever arms, the normal/tangent effective masses and the
// relative normal velocity before solving (used later for restitution).
import { worldCenter } from './body.js';
import { cross, dot, perp } from './vec2.js';

/** Effective mass along direction n for lever arms rA, rB: 1 / (mA + mB + iA*(rA x n)^2 + iB*(rB x n)^2). */
export function effectiveMass(bodyA, bodyB, rA, rB, n) {
  const rnA = cross(rA, n), rnB = cross(rB, n);
  const k = bodyA.invMass + bodyB.invMass + bodyA.invInertia * rnA * rnA + bodyB.invInertia * rnB * rnB;
  return k > 0 ? 1 / k : 0;
}

/** Velocity of the point at lever arm r on body b: v + w x r. */
export function pointVelocity(b, r) {
  return { x: b.v.x - b.w * r.y, y: b.v.y + b.w * r.x };
}

/**
 * Build a contact constraint.
 * @param bodyA body A  @param bodyB body B
 * @param manifold { normal (A->B), points: [{ point, separation }] }
 * @returns { bodyA, bodyB, normal, tangent, points: [{ rA, rB, separation, normalMass, tangentMass,
 *   normalImpulse, tangentImpulse, relVelN }] }
 */
export function buildContactConstraint(bodyA, bodyB, manifold) {
  const normal = { ...manifold.normal };
  const tangent = perp(normal); // rotated +90 degrees
  const cA = worldCenter(bodyA), cB = worldCenter(bodyB);
  const points = manifold.points.map((mp) => {
    const rA = { x: mp.point.x - cA.x, y: mp.point.y - cA.y };
    const rB = { x: mp.point.x - cB.x, y: mp.point.y - cB.y };
    const vA = pointVelocity(bodyA, rA), vB = pointVelocity(bodyB, rB);
    const dv = { x: vB.x - vA.x, y: vB.y - vA.y };
    return {
      rA, rB,
      separation: mp.separation,
      normalMass: effectiveMass(bodyA, bodyB, rA, rB, normal),
      tangentMass: effectiveMass(bodyA, bodyB, rA, rB, tangent),
      normalImpulse: 0,
      tangentImpulse: 0,
      relVelN: dot(dv, normal),
    };
  });
  return { bodyA, bodyB, normal, tangent, points };
}
