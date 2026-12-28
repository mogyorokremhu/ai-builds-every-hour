// Block solver 5.8: solves the two normal constraints of a two-point manifold TOGETHER as a tiny
// linear complementarity problem (LCP), instead of one point at a time. This removes the jitter and
// slow convergence that sequential impulses show for boxes resting flat on the ground.
// Unknowns: the new accumulated normal impulses x1, x2 >= 0 with complementary velocities vn1, vn2 >= 0.
import { cross, dot } from './vec2.js';
import { pointVelocity } from './contact_constraint.js';
import { applyPairImpulse, solveNormalOnce } from './normal_solver.js';

/** 2x2 normal effective-mass matrix K for the two points of a contact (symmetric: k12 === k21). */
export function blockMatrix(contact) {
  const { bodyA: A, bodyB: B, normal: n } = contact;
  const [p1, p2] = contact.points;
  const rnA1 = cross(p1.rA, n), rnB1 = cross(p1.rB, n);
  const rnA2 = cross(p2.rA, n), rnB2 = cross(p2.rB, n);
  const m = A.invMass + B.invMass;
  return {
    k11: m + A.invInertia * rnA1 * rnA1 + B.invInertia * rnB1 * rnB1,
    k22: m + A.invInertia * rnA2 * rnA2 + B.invInertia * rnB2 * rnB2,
    k12: m + A.invInertia * rnA1 * rnA2 + B.invInertia * rnB1 * rnB2,
  };
}

/** Is a 2x2 block system well conditioned enough to invert? (guards near-parallel lever arms) */
export function isWellConditioned(K, maxCondition = 1000) {
  const det = K.k11 * K.k22 - K.k12 * K.k12;
  return K.k11 * K.k11 < maxCondition * det;
}

/**
 * Solve a two-point contact as a block. Falls back to sequential solving for other point counts or
 * ill-conditioned K. Optional per-point `bias` is honoured like in solveNormalOnce.
 * @returns which LCP case was used: 'both' | 'first' | 'second' | 'none' | 'fallback'
 */
export function solveBlock(contact) {
  if (contact.points.length !== 2) { solveNormalOnce(contact); return 'fallback'; }
  const K = blockMatrix(contact);
  if (!isWellConditioned(K)) { solveNormalOnce(contact); return 'fallback'; }
  const { bodyA, bodyB, normal: n } = contact;
  const [p1, p2] = contact.points;
  const a1 = p1.normalImpulse, a2 = p2.normalImpulse;
  const vel = (p) => dot(
    (() => { const vA = pointVelocity(bodyA, p.rA), vB = pointVelocity(bodyB, p.rB); return { x: vB.x - vA.x, y: vB.y - vA.y }; })(), n);
  // b = vn - bias - K*a  (the velocity the pair would have with zero accumulated impulse)
  const b1 = vel(p1) - (p1.bias ?? 0) - (K.k11 * a1 + K.k12 * a2);
  const b2 = vel(p2) - (p2.bias ?? 0) - (K.k12 * a1 + K.k22 * a2);
  const det = K.k11 * K.k22 - K.k12 * K.k12;
  let x1 = 0, x2 = 0, kind = 'none';
  // case 1: both points active -> x = -K^-1 b
  const c1 = -(K.k22 * b1 - K.k12 * b2) / det;
  const c2 = -(K.k11 * b2 - K.k12 * b1) / det;
  if (c1 >= 0 && c2 >= 0) { x1 = c1; x2 = c2; kind = 'both'; }
  else {
    // case 2: only point 1 active, point 2 must then separate (vn2 >= 0)
    const y1 = -b1 / K.k11;
    if (y1 >= 0 && K.k12 * y1 + b2 >= 0) { x1 = y1; kind = 'first'; }
    else {
      // case 3: only point 2 active
      const y2 = -b2 / K.k22;
      if (y2 >= 0 && K.k12 * y2 + b1 >= 0) { x2 = y2; kind = 'second'; }
      else if (b1 >= 0 && b2 >= 0) kind = 'none'; // case 4: both separating
      else { solveNormalOnce(contact); return 'fallback'; }
    }
  }
  const d1 = x1 - a1, d2 = x2 - a2;
  applyPairImpulse(bodyA, bodyB, p1.rA, p1.rB, { x: n.x * d1, y: n.y * d1 });
  applyPairImpulse(bodyA, bodyB, p2.rA, p2.rB, { x: n.x * d2, y: n.y * d2 });
  p1.normalImpulse = x1; p2.normalImpulse = x2;
  return kind;
}

/** Sweep a contact list `iterations` times, using the block solver on every contact. */
export function solveBlocks(contacts, iterations = 10) {
  for (let i = 0; i < iterations; i++) for (const c of contacts) solveBlock(c);
}
