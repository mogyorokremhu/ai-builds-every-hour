// Joints 7.2: distance joint (rigid rod). Keeps two anchor points a fixed distance apart.
// Constraint C = |pB - pA| - length. Velocity constraint: u . (vB + wB x rB - vA - wA x rA) = 0.
import { createJoint, localAnchor, anchorArm, worldAnchor, JOINT_DEFAULTS } from './joint.js';
import { cross, dot, length } from './vec2.js';
import { rot, angleOf } from './rot2.js';

const sub = (a, b) => ({ x: a.x - b.x, y: a.y - b.y });

function pointVel(b, r) { return { x: b.v.x - b.w * r.y, y: b.v.y + b.w * r.x }; }

function impulse(j, P) {
  const { bodyA: a, bodyB: b, rA, rB } = j.state;
  a.v.x -= a.invMass * P.x; a.v.y -= a.invMass * P.y; a.w -= a.invInertia * cross(rA, P);
  b.v.x += b.invMass * P.x; b.v.y += b.invMass * P.y; b.w += b.invInertia * cross(rB, P);
}

function moveBody(b, dx, dy, dAngle) {
  b.xf.p.x += dx; b.xf.p.y += dy;
  if (dAngle !== 0) b.xf.q = rot(angleOf(b.xf.q) + dAngle);
}

/**
 * Create a rigid distance joint between world anchors `anchorA` and `anchorB`.
 * opts: { length (defaults to current anchor distance), collideConnected, breakForce, userData }
 */
export function createDistanceJoint(bodyA, bodyB, anchorA, anchorB, opts = {}) {
  const lA = localAnchor(bodyA, anchorA);
  const lB = localAnchor(bodyB, anchorB);
  const rest = opts.length ?? length(sub(anchorB, anchorA));
  if (!(rest > 0)) throw new RangeError('distance joint length must be > 0');
  const st = { bodyA, bodyB, rA: { x: 0, y: 0 }, rB: { x: 0, y: 0 }, u: { x: 1, y: 0 }, mass: 0, impulse: 0 };

  const j = createJoint('distance', bodyA, bodyB, opts, {
    initVelocity() {
      st.rA = anchorArm(bodyA, lA); st.rB = anchorArm(bodyB, lB);
      const d = sub(worldAnchor(bodyB, lB), worldAnchor(bodyA, lA));
      const len = length(d);
      st.u = len > JOINT_DEFAULTS.linearSlop ? { x: d.x / len, y: d.y / len } : { x: 1, y: 0 };
      const crA = cross(st.rA, st.u), crB = cross(st.rB, st.u);
      const k = bodyA.invMass + bodyB.invMass + bodyA.invInertia * crA * crA + bodyB.invInertia * crB * crB;
      st.mass = k > 0 ? 1 / k : 0;
    },
    warmStart() {
      impulse(j, { x: st.u.x * st.impulse, y: st.u.y * st.impulse });
    },
    solveVelocity() {
      const Cdot = dot(st.u, sub(pointVel(bodyB, st.rB), pointVel(bodyA, st.rA)));
      const lambda = -st.mass * Cdot;
      st.impulse += lambda;
      j.lastImpulse = st.impulse;
      impulse(j, { x: st.u.x * lambda, y: st.u.y * lambda });
    },
    solvePosition() {
      const rA = anchorArm(bodyA, lA), rB = anchorArm(bodyB, lB);
      const d = sub(worldAnchor(bodyB, lB), worldAnchor(bodyA, lA));
      const len = length(d);
      if (len < 1e-12) return true;
      const u = { x: d.x / len, y: d.y / len };
      const C = Math.max(-0.2, Math.min(0.2, len - rest));
      const crA = cross(rA, u), crB = cross(rB, u);
      const k = bodyA.invMass + bodyB.invMass + bodyA.invInertia * crA * crA + bodyB.invInertia * crB * crB;
      const lambda = k > 0 ? -C / k : 0;
      const P = { x: u.x * lambda, y: u.y * lambda };
      moveBody(bodyA, -bodyA.invMass * P.x, -bodyA.invMass * P.y, -bodyA.invInertia * cross(rA, P));
      moveBody(bodyB, bodyB.invMass * P.x, bodyB.invMass * P.y, bodyB.invInertia * cross(rB, P));
      return Math.abs(len - rest) < JOINT_DEFAULTS.linearSlop;
    },
    reaction() { return { x: st.u.x * st.impulse, y: st.u.y * st.impulse }; },
  });
  j.state = st;
  j.localAnchorA = lA; j.localAnchorB = lB;
  j.restLength = rest;
  return j;
}

/** Current stretch (positive = longer than the rod). */
export function stretch(j) {
  return length(sub(worldAnchor(j.bodyB, j.localAnchorB), worldAnchor(j.bodyA, j.localAnchorA))) - j.restLength;
}
