// Joints 7.7: rope joint. A one-sided distance joint: anchors may come closer freely but can
// never be farther apart than maxLength. Impulse along the rope is clamped so it only pulls.
import { createJoint, localAnchor, anchorArm, worldAnchor, JOINT_DEFAULTS } from './joint.js';
import { cross, dot, length } from './vec2.js';
import { rot, angleOf } from './rot2.js';

const sub = (a, b) => ({ x: a.x - b.x, y: a.y - b.y });
const pointVel = (b, r) => ({ x: b.v.x - b.w * r.y, y: b.v.y + b.w * r.x });

function impulse(st, P) {
  const { bodyA: a, bodyB: b, rA, rB } = st;
  a.v.x -= a.invMass * P.x; a.v.y -= a.invMass * P.y; a.w -= a.invInertia * cross(rA, P);
  b.v.x += b.invMass * P.x; b.v.y += b.invMass * P.y; b.w += b.invInertia * cross(rB, P);
}

function moveBody(b, dx, dy, dAngle) {
  b.xf.p.x += dx; b.xf.p.y += dy;
  if (dAngle !== 0) b.xf.q = rot(angleOf(b.xf.q) + dAngle);
}

/**
 * Create a rope joint between world anchors. opts: { maxLength (defaults to current distance),
 * collideConnected, breakForce, userData }.
 */
export function createRopeJoint(bodyA, bodyB, anchorA, anchorB, opts = {}) {
  const lA = localAnchor(bodyA, anchorA);
  const lB = localAnchor(bodyB, anchorB);
  const maxLength = opts.maxLength ?? length(sub(anchorB, anchorA));
  if (!(maxLength > 0)) throw new RangeError('rope maxLength must be > 0');
  const st = { bodyA, bodyB, rA: { x: 0, y: 0 }, rB: { x: 0, y: 0 }, u: { x: 1, y: 0 },
    mass: 0, impulse: 0, bias: 0, slack: 0, dt: 1 / 60 };

  const j = createJoint('rope', bodyA, bodyB, opts, {
    initVelocity(dt) {
      st.dt = dt || 1 / 60;
      st.rA = anchorArm(bodyA, lA); st.rB = anchorArm(bodyB, lB);
      const d = sub(worldAnchor(bodyB, lB), worldAnchor(bodyA, lA));
      const len = length(d);
      st.u = len > JOINT_DEFAULTS.linearSlop ? { x: d.x / len, y: d.y / len } : { x: 1, y: 0 };
      const crA = cross(st.rA, st.u), crB = cross(st.rB, st.u);
      const k = bodyA.invMass + bodyB.invMass + bodyA.invInertia * crA * crA + bodyB.invInertia * crB * crB;
      st.mass = k > 0 ? 1 / k : 0;
      st.slack = len - maxLength; // > 0 means taut/stretched, < 0 means slack
    },
    warmStart() {
      if (st.slack < 0) { st.impulse = 0; return; }
      impulse(st, { x: st.u.x * st.impulse, y: st.u.y * st.impulse });
    },
    solveVelocity() {
      const Cdot = dot(st.u, sub(pointVel(bodyB, st.rB), pointVel(bodyA, st.rA)));
      // Speculative: when slack, allow closing speed up to slack/dt before the rope bites.
      const target = st.slack < 0 ? st.slack / st.dt : 0;
      let lambda = -st.mass * (Cdot + target);
      const old = st.impulse;
      st.impulse = Math.min(0, old + lambda); // rope only pulls (impulse along u is <= 0)
      lambda = st.impulse - old;
      j.lastImpulse = st.impulse;
      impulse(st, { x: st.u.x * lambda, y: st.u.y * lambda });
    },
    solvePosition() {
      const rA = anchorArm(bodyA, lA), rB = anchorArm(bodyB, lB);
      const d = sub(worldAnchor(bodyB, lB), worldAnchor(bodyA, lA));
      const len = length(d);
      if (len < 1e-12) return true;
      const err = len - maxLength;
      if (err <= 0) return true;
      const u = { x: d.x / len, y: d.y / len };
      const C = Math.min(0.2, err);
      const crA = cross(rA, u), crB = cross(rB, u);
      const k = bodyA.invMass + bodyB.invMass + bodyA.invInertia * crA * crA + bodyB.invInertia * crB * crB;
      const lambda = k > 0 ? -C / k : 0;
      const P = { x: u.x * lambda, y: u.y * lambda };
      moveBody(bodyA, -bodyA.invMass * P.x, -bodyA.invMass * P.y, -bodyA.invInertia * cross(rA, P));
      moveBody(bodyB, bodyB.invMass * P.x, bodyB.invMass * P.y, bodyB.invInertia * cross(rB, P));
      return err < JOINT_DEFAULTS.linearSlop;
    },
    reaction() { return { x: st.u.x * st.impulse, y: st.u.y * st.impulse }; },
  });
  j.state = st;
  j.localAnchorA = lA; j.localAnchorB = lB;
  j.maxLength = maxLength;
  return j;
}

/** True when the rope is pulled tight (anchor distance >= maxLength - slop). */
export function isTaut(j) {
  return ropeSlack(j) <= JOINT_DEFAULTS.linearSlop;
}

/** Remaining slack (>= 0 when loose, negative when overstretched). */
export function ropeSlack(j) {
  return j.maxLength - length(sub(worldAnchor(j.bodyB, j.localAnchorB), worldAnchor(j.bodyA, j.localAnchorA)));
}
