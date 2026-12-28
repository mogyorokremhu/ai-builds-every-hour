// Joints 7.4: spring joint. A soft distance constraint with frequency (Hz) and damping ratio.
// Soft constraint (Box2D style): lambda = -m_eff * (Cdot + beta*C + gamma*impulse), where
//   omega = 2*pi*f, d = 2*m*zeta*omega, k = m*omega^2, gamma = 1/(dt*(d + dt*k)), beta = dt*k*gamma.
// No position pass: softness is the whole point, so solvePosition always reports success.
import { createJoint, localAnchor, anchorArm, worldAnchor, JOINT_DEFAULTS } from './joint.js';
import { cross, dot, length } from './vec2.js';

const sub = (a, b) => ({ x: a.x - b.x, y: a.y - b.y });
function pointVel(b, r) { return { x: b.v.x - b.w * r.y, y: b.v.y + b.w * r.x }; }

function impulse(st, P) {
  const { bodyA: a, bodyB: b, rA, rB } = st;
  a.v.x -= a.invMass * P.x; a.v.y -= a.invMass * P.y; a.w -= a.invInertia * cross(rA, P);
  b.v.x += b.invMass * P.x; b.v.y += b.invMass * P.y; b.w += b.invInertia * cross(rB, P);
}

/**
 * Create a spring joint between world anchors.
 * opts: { restLength (default current distance), frequency (Hz, default 4), dampingRatio (default 0.5),
 *         collideConnected, breakForce, userData }
 */
export function createSpringJoint(bodyA, bodyB, anchorA, anchorB, opts = {}) {
  const lA = localAnchor(bodyA, anchorA);
  const lB = localAnchor(bodyB, anchorB);
  const rest = opts.restLength ?? length(sub(anchorB, anchorA));
  const frequency = opts.frequency ?? 4;
  const dampingRatio = opts.dampingRatio ?? 0.5;
  if (!(rest > 0)) throw new RangeError('spring rest length must be > 0');
  if (!(frequency > 0)) throw new RangeError('spring frequency must be > 0');
  if (dampingRatio < 0) throw new RangeError('damping ratio must be >= 0');
  const st = {
    bodyA, bodyB, rA: { x: 0, y: 0 }, rB: { x: 0, y: 0 }, u: { x: 1, y: 0 },
    mass: 0, gamma: 0, bias: 0, impulse: 0,
  };

  const j = createJoint('spring', bodyA, bodyB, opts, {
    initVelocity(dt) {
      st.rA = anchorArm(bodyA, lA); st.rB = anchorArm(bodyB, lB);
      const d = sub(worldAnchor(bodyB, lB), worldAnchor(bodyA, lA));
      const len = length(d);
      st.u = len > JOINT_DEFAULTS.linearSlop ? { x: d.x / len, y: d.y / len } : { x: 1, y: 0 };
      const crA = cross(st.rA, st.u), crB = cross(st.rB, st.u);
      const invMass = bodyA.invMass + bodyB.invMass + bodyA.invInertia * crA * crA + bodyB.invInertia * crB * crB;
      const m = invMass > 0 ? 1 / invMass : 0;
      const omega = 2 * Math.PI * frequency;
      const damp = 2 * m * dampingRatio * omega;
      const k = m * omega * omega;
      const g = dt * (damp + dt * k);
      st.gamma = g > 0 ? 1 / g : 0;
      st.bias = (len - rest) * dt * k * st.gamma;
      const soft = invMass + st.gamma;
      st.mass = soft > 0 ? 1 / soft : 0;
    },
    warmStart() { impulse(st, { x: st.u.x * st.impulse, y: st.u.y * st.impulse }); },
    solveVelocity() {
      const Cdot = dot(st.u, sub(pointVel(bodyB, st.rB), pointVel(bodyA, st.rA)));
      const lambda = -st.mass * (Cdot + st.bias + st.gamma * st.impulse);
      st.impulse += lambda;
      j.lastImpulse = st.impulse;
      impulse(st, { x: st.u.x * lambda, y: st.u.y * lambda });
    },
    solvePosition() { return true; },
    reaction() { return { x: st.u.x * st.impulse, y: st.u.y * st.impulse }; },
  });
  j.state = st;
  j.localAnchorA = lA; j.localAnchorB = lB;
  j.restLength = rest; j.frequency = frequency; j.dampingRatio = dampingRatio;
  return j;
}

/** Current extension (positive = stretched past rest length). */
export function extension(j) {
  return length(sub(worldAnchor(j.bodyB, j.localAnchorB), worldAnchor(j.bodyA, j.localAnchorA))) - j.restLength;
}

/** Elastic potential energy implied by the joint's frequency and the reduced mass of its bodies. */
export function springEnergy(j) {
  const ia = j.bodyA.invMass, ib = j.bodyB.invMass;
  const inv = ia + ib;
  if (inv <= 0) return 0;
  const k = (1 / inv) * (2 * Math.PI * j.frequency) ** 2;
  return 0.5 * k * extension(j) ** 2;
}
