// Joints 7.6: prismatic (slider) joint. Bodies may only translate relative to each other along an
// axis fixed in bodyA; perpendicular motion and relative rotation are locked (2x2 block solve).
// Optional motor drives the slide speed (force-capped) and optional limits bound the translation.
import { createJoint, localAnchor, anchorArm, worldAnchor, JOINT_DEFAULTS } from './joint.js';
import { cross } from './vec2.js';
import { rot, rotate, rotateInv, angleOf } from './rot2.js';

const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));

function moveBody(b, dx, dy, dAngle) {
  b.xf.p.x += dx; b.xf.p.y += dy;
  if (dAngle !== 0) b.xf.q = rot(angleOf(b.xf.q) + dAngle);
}

/** Geometry of the joint for the current body poses. */
function frame(st) {
  const { bodyA, bodyB } = st;
  const rA = anchorArm(bodyA, st.lA), rB = anchorArm(bodyB, st.lB);
  const pa = worldAnchor(bodyA, st.lA), pb = worldAnchor(bodyB, st.lB);
  const d = { x: pb.x - pa.x, y: pb.y - pa.y };
  const axis = rotate(bodyA.xf.q, st.axisLocal);
  const perp = { x: -axis.y, y: axis.x };
  const dr = { x: d.x + rA.x, y: d.y + rA.y };
  return { rA, rB, d, axis, perp, a1: cross(dr, axis), a2: cross(rB, axis), s1: cross(dr, perp), s2: cross(rB, perp) };
}

function applyImpulse(a, b, P, LA, LB) {
  a.v.x -= a.invMass * P.x; a.v.y -= a.invMass * P.y; a.w -= a.invInertia * LA;
  b.v.x += b.invMass * P.x; b.v.y += b.invMass * P.y; b.w += b.invInertia * LB;
}

/**
 * Slider between bodyA and bodyB through world `anchor` along world direction `axis`.
 * opts: { enableLimit, lower, upper, enableMotor, motorSpeed, maxMotorForce, collideConnected, breakForce }
 */
export function createPrismaticJoint(bodyA, bodyB, anchor, axis, opts = {}) {
  const len = Math.hypot(axis.x, axis.y);
  if (len === 0) throw new Error('prismatic axis must be non-zero');
  const st = {
    bodyA, bodyB,
    lA: localAnchor(bodyA, anchor), lB: localAnchor(bodyB, anchor),
    axisLocal: rotateInv(bodyA.xf.q, { x: axis.x / len, y: axis.y / len }),
    refAngle: angleOf(bodyB.xf.q) - angleOf(bodyA.xf.q),
    f: null, K: [0, 0, 0], axialMass: 0,
    imp: { x: 0, y: 0 },   // accumulated perpendicular / angular impulse
    axial: 0,              // accumulated motor impulse
    limit: 0,              // accumulated limit impulse
    enableLimit: opts.enableLimit ?? false, lower: opts.lower ?? 0, upper: opts.upper ?? 0,
    enableMotor: opts.enableMotor ?? false, motorSpeed: opts.motorSpeed ?? 0, maxMotorForce: opts.maxMotorForce ?? 0,
  };

  const j = createJoint('prismatic', bodyA, bodyB, opts, {
    initVelocity() {
      const f = st.f = frame(st);
      const mA = bodyA.invMass, mB = bodyB.invMass, iA = bodyA.invInertia, iB = bodyB.invInertia;
      st.K = [mA + mB + iA * f.s1 * f.s1 + iB * f.s2 * f.s2, iA * f.s1 + iB * f.s2, iA + iB || 1];
      const k = mA + mB + iA * f.a1 * f.a1 + iB * f.a2 * f.a2;
      st.axialMass = k > 0 ? 1 / k : 0;
    },
    warmStart() {
      const f = st.f;
      const P = { x: f.perp.x * st.imp.x + f.axis.x * (st.axial + st.limit), y: f.perp.y * st.imp.x + f.axis.y * (st.axial + st.limit) };
      const ax = st.axial + st.limit;
      applyImpulse(bodyA, bodyB, P, st.imp.x * f.s1 + st.imp.y + ax * f.a1, st.imp.x * f.s2 + st.imp.y + ax * f.a2);
    },
    solveVelocity(dt) {
      const f = st.f;
      const axialCdot = () => f.axis.x * (bodyB.v.x - bodyA.v.x) + f.axis.y * (bodyB.v.y - bodyA.v.y) + f.a2 * bodyB.w - f.a1 * bodyA.w;
      const pushAxial = (lam) => applyImpulse(bodyA, bodyB, { x: f.axis.x * lam, y: f.axis.y * lam }, lam * f.a1, lam * f.a2);
      // motor
      if (st.enableMotor) {
        const lam = st.axialMass * (st.motorSpeed - axialCdot());
        const old = st.axial, max = st.maxMotorForce * dt;
        st.axial = clamp(old + lam, -max, max);
        pushAxial(st.axial - old);
      }
      // limits (speculative: allow approach only up to the remaining gap)
      if (st.enableLimit) {
        const t = f.d.x * f.axis.x + f.d.y * f.axis.y;
        const lo = t - st.lower, hi = st.upper - t;
        let lam = -st.axialMass * (axialCdot() + Math.max(lo, 0) / dt);
        let old = st.limit;
        if (lo <= hi) { st.limit = Math.max(old + lam, 0); pushAxial(st.limit - old); }
        if (hi < lo) {
          lam = -st.axialMass * (-axialCdot() + Math.max(hi, 0) / dt);
          old = st.limit;
          st.limit = Math.min(old - lam, 0);
          pushAxial(st.limit - old);
        }
      }
      // perpendicular + angular lock
      const c1 = f.perp.x * (bodyB.v.x - bodyA.v.x) + f.perp.y * (bodyB.v.y - bodyA.v.y) + f.s2 * bodyB.w - f.s1 * bodyA.w;
      const c2 = bodyB.w - bodyA.w;
      const [k11, k12, k22] = st.K;
      const det = k11 * k22 - k12 * k12;
      const inv = Math.abs(det) > 1e-12 ? 1 / det : 0;
      const l1 = inv * (-k22 * c1 + k12 * c2), l2 = inv * (k12 * c1 - k11 * c2);
      st.imp.x += l1; st.imp.y += l2;
      applyImpulse(bodyA, bodyB, { x: f.perp.x * l1, y: f.perp.y * l1 }, l1 * f.s1 + l2, l1 * f.s2 + l2);
      j.lastImpulse = Math.hypot(st.imp.x, st.axial + st.limit);
    },
    solvePosition() {
      const f = frame(st);
      const mA = bodyA.invMass, mB = bodyB.invMass, iA = bodyA.invInertia, iB = bodyB.invInertia;
      const C1 = clamp(f.perp.x * f.d.x + f.perp.y * f.d.y, -0.2, 0.2);
      const C2 = clamp(angleOf(bodyB.xf.q) - angleOf(bodyA.xf.q) - st.refAngle, -0.2, 0.2);
      const k11 = mA + mB + iA * f.s1 * f.s1 + iB * f.s2 * f.s2, k12 = iA * f.s1 + iB * f.s2, k22 = iA + iB || 1;
      const det = k11 * k22 - k12 * k12;
      const inv = Math.abs(det) > 1e-12 ? 1 / det : 0;
      const l1 = inv * (-k22 * C1 + k12 * C2), l2 = inv * (k12 * C1 - k11 * C2);
      let P = { x: f.perp.x * l1, y: f.perp.y * l1 }, LA = l1 * f.s1 + l2, LB = l1 * f.s2 + l2;
      let limitErr = 0;
      if (st.enableLimit) {
        const t = f.d.x * f.axis.x + f.d.y * f.axis.y;
        let C = 0;
        if (t < st.lower) C = clamp(t - st.lower + JOINT_DEFAULTS.linearSlop, -0.2, 0);
        else if (t > st.upper) C = clamp(t - st.upper - JOINT_DEFAULTS.linearSlop, 0, 0.2);
        if (C !== 0) {
          const k = mA + mB + iA * f.a1 * f.a1 + iB * f.a2 * f.a2;
          const lam = k > 0 ? -C / k : 0;
          P = { x: P.x + f.axis.x * lam, y: P.y + f.axis.y * lam }; LA += lam * f.a1; LB += lam * f.a2;
          limitErr = Math.abs(C);
        }
      }
      moveBody(bodyA, -mA * P.x, -mA * P.y, -iA * LA);
      moveBody(bodyB, mB * P.x, mB * P.y, iB * LB);
      return Math.abs(C1) <= JOINT_DEFAULTS.linearSlop && Math.abs(C2) <= 0.035 && limitErr <= JOINT_DEFAULTS.linearSlop;
    },
    reaction() { return { x: st.f ? st.f.perp.x * st.imp.x : 0, y: st.f ? st.f.perp.y * st.imp.x : 0 }; },
  });
  j.state = st;
  return j;
}

/** Current slide distance of bodyB's anchor along the axis, relative to bodyA's anchor. */
export function translation(j) {
  const f = frame(j.state);
  return f.d.x * f.axis.x + f.d.y * f.axis.y;
}

/** Rate of change of translation (m/s). */
export function speed(j) {
  const st = j.state, f = frame(st), a = st.bodyA, b = st.bodyB;
  return f.axis.x * (b.v.x - a.v.x) + f.axis.y * (b.v.y - a.v.y) + f.a2 * b.w - f.a1 * a.w;
}

/** Change motor/limit settings at runtime. */
export function configure(j, o) {
  Object.assign(j.state, o);
  if (o.lower !== undefined || o.upper !== undefined) {
    if (j.state.lower > j.state.upper) throw new RangeError('lower must be <= upper');
  }
  return j;
}
