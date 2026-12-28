// Joints 7.3: revolute (pin) joint with optional motor and angle limits.
// Point constraint keeps both anchors coincident (2 DOF removed); the relative angle
// theta = angleB - angleA - referenceAngle may be limited and/or driven by a motor.
import { createJoint, localAnchor, anchorArm, worldAnchor, JOINT_DEFAULTS } from './joint.js';
import { angleOf, rot } from './rot2.js';

function moveBody(b, dx, dy, dAngle) {
  b.xf.p.x += dx; b.xf.p.y += dy;
  if (dAngle !== 0) b.xf.q = rot(angleOf(b.xf.q) + dAngle);
}

const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));

/**
 * Create a pin joint at world point `anchor`.
 * opts: { enableLimit, lowerAngle, upperAngle, enableMotor, motorSpeed, maxMotorTorque,
 *         collideConnected, breakForce, userData }
 */
export function createRevoluteJoint(bodyA, bodyB, anchor, opts = {}) {
  const lA = localAnchor(bodyA, anchor);
  const lB = localAnchor(bodyB, anchor);
  const ref = angleOf(bodyB.xf.q) - angleOf(bodyA.xf.q);
  const lower = opts.lowerAngle ?? 0, upper = opts.upperAngle ?? 0;
  if (lower > upper) throw new RangeError('lowerAngle must be <= upperAngle');
  const st = {
    rA: { x: 0, y: 0 }, rB: { x: 0, y: 0 },
    K: [0, 0, 0, 0], axialMass: 0,
    impulse: { x: 0, y: 0 }, motorImpulse: 0, limitImpulse: 0, limitState: 'inactive',
  };
  const j = createJoint('revolute', bodyA, bodyB, opts, {
    initVelocity(dt) {
      st.rA = anchorArm(bodyA, lA); st.rB = anchorArm(bodyB, lB);
      const mA = bodyA.invMass, mB = bodyB.invMass, iA = bodyA.invInertia, iB = bodyB.invInertia;
      const { rA, rB } = st;
      st.K = [
        mA + mB + rA.y * rA.y * iA + rB.y * rB.y * iB,
        -rA.y * rA.x * iA - rB.y * rB.x * iB,
        -rA.y * rA.x * iA - rB.y * rB.x * iB,
        mA + mB + rA.x * rA.x * iA + rB.x * rB.x * iB,
      ];
      const k = iA + iB;
      st.axialMass = k > 0 ? 1 / k : 0;
      const theta = j.angle();
      if (j.enableLimit && k > 0) {
        if (Math.abs(upper - lower) < 2 * 0.0349) st.limitState = 'equal';
        else if (theta <= lower) { if (st.limitState !== 'lower') st.limitImpulse = 0; st.limitState = 'lower'; }
        else if (theta >= upper) { if (st.limitState !== 'upper') st.limitImpulse = 0; st.limitState = 'upper'; }
        else { st.limitState = 'inactive'; st.limitImpulse = 0; }
      } else { st.limitState = 'inactive'; st.limitImpulse = 0; }
      if (!j.enableMotor) st.motorImpulse = 0;
    },
    warmStart() {
      const { rA, rB, impulse } = st;
      const axial = st.motorImpulse + st.limitImpulse;
      bodyA.v.x -= bodyA.invMass * impulse.x; bodyA.v.y -= bodyA.invMass * impulse.y;
      bodyA.w -= bodyA.invInertia * (rA.x * impulse.y - rA.y * impulse.x + axial);
      bodyB.v.x += bodyB.invMass * impulse.x; bodyB.v.y += bodyB.invMass * impulse.y;
      bodyB.w += bodyB.invInertia * (rB.x * impulse.y - rB.y * impulse.x + axial);
    },
    solveVelocity(dt) {
      const iA = bodyA.invInertia, iB = bodyB.invInertia;
      // Motor
      if (j.enableMotor && st.limitState !== 'equal' && st.axialMass > 0) {
        const Cdot = bodyB.w - bodyA.w - j.motorSpeed;
        let lambda = -st.axialMass * Cdot;
        const maxI = dt * j.maxMotorTorque;
        const old = st.motorImpulse;
        st.motorImpulse = clamp(old + lambda, -maxI, maxI);
        lambda = st.motorImpulse - old;
        bodyA.w -= iA * lambda; bodyB.w += iB * lambda;
      }
      // Limit
      if (st.limitState !== 'inactive') {
        const Cdot = bodyB.w - bodyA.w;
        let lambda = -st.axialMass * Cdot;
        const old = st.limitImpulse;
        if (st.limitState === 'equal') st.limitImpulse += lambda;
        else if (st.limitState === 'lower') st.limitImpulse = Math.max(old + lambda, 0);
        else st.limitImpulse = Math.min(old + lambda, 0);
        lambda = st.limitImpulse - old;
        bodyA.w -= iA * lambda; bodyB.w += iB * lambda;
      }
      // Point constraint
      const { rA, rB, K } = st;
      const cx = bodyB.v.x - bodyB.w * rB.y - bodyA.v.x + bodyA.w * rA.y;
      const cy = bodyB.v.y + bodyB.w * rB.x - bodyA.v.y - bodyA.w * rA.x;
      const det = K[0] * K[3] - K[1] * K[2];
      if (Math.abs(det) < 1e-12) return;
      const px = -(K[3] * cx - K[1] * cy) / det, py = -(-K[2] * cx + K[0] * cy) / det;
      st.impulse.x += px; st.impulse.y += py;
      bodyA.v.x -= bodyA.invMass * px; bodyA.v.y -= bodyA.invMass * py;
      bodyA.w -= iA * (rA.x * py - rA.y * px);
      bodyB.v.x += bodyB.invMass * px; bodyB.v.y += bodyB.invMass * py;
      bodyB.w += iB * (rB.x * py - rB.y * px);
      j.lastImpulse = Math.hypot(st.impulse.x, st.impulse.y);
    },
    solvePosition() {
      let angleError = 0;
      if (j.enableLimit && (bodyA.invInertia + bodyB.invInertia) > 0) {
        const theta = j.angle();
        let C = 0;
        if (Math.abs(upper - lower) < 2 * 0.0349) C = clamp(theta - lower, -0.14, 0.14);
        else if (theta <= lower) C = clamp(theta - lower + 0.0349, -0.14, 0);
        else if (theta >= upper) C = clamp(theta - upper - 0.0349, 0, 0.14);
        const lambda = -C / (bodyA.invInertia + bodyB.invInertia);
        moveBody(bodyA, 0, 0, -bodyA.invInertia * lambda);
        moveBody(bodyB, 0, 0, bodyB.invInertia * lambda);
        angleError = Math.abs(C);
      }
      const rA = anchorArm(bodyA, lA), rB = anchorArm(bodyB, lB);
      const wa = worldAnchor(bodyA, lA), wb = worldAnchor(bodyB, lB);
      let Cx = wb.x - wa.x, Cy = wb.y - wa.y;
      const err = Math.hypot(Cx, Cy);
      const mA = bodyA.invMass, mB = bodyB.invMass, iA = bodyA.invInertia, iB = bodyB.invInertia;
      const k00 = mA + mB + rA.y * rA.y * iA + rB.y * rB.y * iB;
      const k01 = -rA.y * rA.x * iA - rB.y * rB.x * iB;
      const k11 = mA + mB + rA.x * rA.x * iA + rB.x * rB.x * iB;
      const det = k00 * k11 - k01 * k01;
      if (Math.abs(det) > 1e-12) {
        const px = -(k11 * Cx - k01 * Cy) / det, py = -(-k01 * Cx + k00 * Cy) / det;
        moveBody(bodyA, -mA * px, -mA * py, -iA * (rA.x * py - rA.y * px));
        moveBody(bodyB, mB * px, mB * py, iB * (rB.x * py - rB.y * px));
      }
      return err < JOINT_DEFAULTS.linearSlop && angleError < 0.0349 * 2;
    },
    reaction() { return { x: st.impulse.x, y: st.impulse.y }; },
  });
  j.state = st;
  j.localAnchorA = lA; j.localAnchorB = lB; j.referenceAngle = ref;
  j.enableLimit = !!opts.enableLimit; j.lowerAngle = lower; j.upperAngle = upper;
  j.enableMotor = !!opts.enableMotor; j.motorSpeed = opts.motorSpeed ?? 0;
  j.maxMotorTorque = opts.maxMotorTorque ?? 0;
  /** Current relative angle (radians). */
  j.angle = () => angleOf(bodyB.xf.q) - angleOf(bodyA.xf.q) - ref;
  /** Current relative angular speed. */
  j.speed = () => bodyB.w - bodyA.w;
  return j;
}

/** Torque the motor applied last step. */
export const motorTorque = (j, dt) => j.state.motorImpulse / dt;
