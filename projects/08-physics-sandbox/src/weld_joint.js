// Joints 7.5: weld joint. Glues two bodies together at an anchor: removes both translation
// (2 constraints) and relative rotation (1 constraint) with a coupled 3x3 block solve.
import { createJoint, localAnchor, anchorArm, worldAnchor, JOINT_DEFAULTS } from './joint.js';
import { cross } from './vec2.js';
import { rot, angleOf } from './rot2.js';

/** Solve the symmetric 3x3 system K x = b. Falls back to the 2x2 block when rotation is locked by mass. */
export function solve3(K, b) {
  const [k11, k12, k13, k22, k23, k33] = K;
  if (k33 <= 1e-12) { // both bodies have infinite inertia: only point constraint is solvable
    const det = k11 * k22 - k12 * k12;
    if (Math.abs(det) < 1e-12) return { x: 0, y: 0, z: 0 };
    return { x: (k22 * b.x - k12 * b.y) / det, y: (k11 * b.y - k12 * b.x) / det, z: 0 };
  }
  const det = k11 * (k22 * k33 - k23 * k23) - k12 * (k12 * k33 - k23 * k13) + k13 * (k12 * k23 - k22 * k13);
  if (Math.abs(det) < 1e-12) return { x: 0, y: 0, z: 0 };
  const inv = 1 / det;
  const x = b.x * (k22 * k33 - k23 * k23) + b.y * (k13 * k23 - k12 * k33) + b.z * (k12 * k23 - k13 * k22);
  const y = b.x * (k13 * k23 - k12 * k33) + b.y * (k11 * k33 - k13 * k13) + b.z * (k12 * k13 - k11 * k23);
  const z = b.x * (k12 * k23 - k13 * k22) + b.y * (k12 * k13 - k11 * k23) + b.z * (k11 * k22 - k12 * k12);
  return { x: x * inv, y: y * inv, z: z * inv };
}

function kMatrix(a, b, rA, rB) {
  const mA = a.invMass, mB = b.invMass, iA = a.invInertia, iB = b.invInertia;
  return [
    mA + mB + rA.y * rA.y * iA + rB.y * rB.y * iB,
    -rA.y * rA.x * iA - rB.y * rB.x * iB,
    -rA.y * iA - rB.y * iB,
    mA + mB + rA.x * rA.x * iA + rB.x * rB.x * iB,
    rA.x * iA + rB.x * iB,
    iA + iB,
  ];
}

function apply(a, b, rA, rB, P, L) {
  a.v.x -= a.invMass * P.x; a.v.y -= a.invMass * P.y; a.w -= a.invInertia * (cross(rA, P) + L);
  b.v.x += b.invMass * P.x; b.v.y += b.invMass * P.y; b.w += b.invInertia * (cross(rB, P) + L);
}

function moveBody(b, dx, dy, dAngle) {
  b.xf.p.x += dx; b.xf.p.y += dy;
  if (dAngle !== 0) b.xf.q = rot(angleOf(b.xf.q) + dAngle);
}

/**
 * Weld bodyA and bodyB together at world `anchor`.
 * opts: { collideConnected, breakForce, userData }. The relative angle at creation is preserved.
 */
export function createWeldJoint(bodyA, bodyB, anchor, opts = {}) {
  const lA = localAnchor(bodyA, anchor), lB = localAnchor(bodyB, anchor);
  const refAngle = angleOf(bodyB.xf.q) - angleOf(bodyA.xf.q);
  const st = { bodyA, bodyB, rA: { x: 0, y: 0 }, rB: { x: 0, y: 0 }, K: null, P: { x: 0, y: 0 }, L: 0 };

  const j = createJoint('weld', bodyA, bodyB, opts, {
    initVelocity() {
      st.rA = anchorArm(bodyA, lA); st.rB = anchorArm(bodyB, lB);
      st.K = kMatrix(bodyA, bodyB, st.rA, st.rB);
    },
    warmStart() { apply(bodyA, bodyB, st.rA, st.rB, st.P, st.L); },
    solveVelocity() {
      const { rA, rB } = st;
      const cdot = {
        x: bodyB.v.x - bodyB.w * rB.y - bodyA.v.x + bodyA.w * rA.y,
        y: bodyB.v.y + bodyB.w * rB.x - bodyA.v.y - bodyA.w * rA.x,
        z: bodyB.w - bodyA.w,
      };
      const s = solve3(st.K, { x: -cdot.x, y: -cdot.y, z: -cdot.z });
      const P = { x: s.x, y: s.y };
      st.P.x += P.x; st.P.y += P.y; st.L += s.z;
      j.lastImpulse = Math.hypot(st.P.x, st.P.y);
      apply(bodyA, bodyB, rA, rB, P, s.z);
    },
    solvePosition() {
      const rA = anchorArm(bodyA, lA), rB = anchorArm(bodyB, lB);
      const d = worldAnchor(bodyB, lB), e = worldAnchor(bodyA, lA);
      const clamp = (v) => Math.max(-0.2, Math.min(0.2, v));
      const C = { x: clamp(d.x - e.x), y: clamp(d.y - e.y), z: clamp(angleOf(bodyB.xf.q) - angleOf(bodyA.xf.q) - refAngle) };
      const s = solve3(kMatrix(bodyA, bodyB, rA, rB), { x: -C.x, y: -C.y, z: -C.z });
      const P = { x: s.x, y: s.y };
      moveBody(bodyA, -bodyA.invMass * P.x, -bodyA.invMass * P.y, -bodyA.invInertia * (cross(rA, P) + s.z));
      moveBody(bodyB, bodyB.invMass * P.x, bodyB.invMass * P.y, bodyB.invInertia * (cross(rB, P) + s.z));
      return Math.hypot(C.x, C.y) < JOINT_DEFAULTS.linearSlop && Math.abs(C.z) < (JOINT_DEFAULTS.angularSlop ?? 0.035);
    },
    reaction() { return { x: st.P.x, y: st.P.y }; },
  });
  j.state = st;
  j.localAnchorA = lA; j.localAnchorB = lB; j.referenceAngle = refAngle;
  return j;
}

/** Relative angle error (radians) between the bodies versus the weld's reference angle. */
export function angleError(j) {
  return angleOf(j.bodyB.xf.q) - angleOf(j.bodyA.xf.q) - j.referenceAngle;
}

/** Linear separation (metres) of the two anchor points. */
export function separation(j) {
  const a = worldAnchor(j.bodyA, j.localAnchorA), b = worldAnchor(j.bodyB, j.localAnchorB);
  return Math.hypot(b.x - a.x, b.y - a.y);
}
