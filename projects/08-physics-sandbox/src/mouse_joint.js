// Joints 7.8: mouse joint for dragging. A soft point constraint that pulls a body's anchor
// toward a movable world target, like a spring with a force cap. No position pass: softness
// (frequency + damping ratio) does the work, and maxForce keeps a drag from launching bodies.
import { createJoint, localAnchor, anchorArm, worldAnchor } from './joint.js';
import { cross } from './vec2.js';

const pointVel = (b, r) => ({ x: b.v.x - b.w * r.y, y: b.v.y + b.w * r.x });

/**
 * Create a mouse joint. `ground` is any (usually static) body used as the other end.
 * opts: { frequency (Hz, default 5), dampingRatio (default 0.7), maxForce (default 1000 * mass) }.
 */
export function createMouseJoint(ground, body, target, opts = {}) {
  if (body.invMass <= 0) throw new RangeError('mouse joint needs a dynamic body');
  const frequency = opts.frequency ?? 5;
  const dampingRatio = opts.dampingRatio ?? 0.7;
  if (!(frequency > 0)) throw new RangeError('frequency must be > 0');
  const maxForce = opts.maxForce ?? 1000 / body.invMass;
  const lB = localAnchor(body, target);
  const st = { target: { x: target.x, y: target.y }, rB: { x: 0, y: 0 }, impulse: { x: 0, y: 0 },
    K: [0, 0, 0, 0], C: { x: 0, y: 0 }, gamma: 0, beta: 0, dt: 1 / 60 };

  const j = createJoint('mouse', ground, body, opts, {
    initVelocity(dt) {
      st.dt = dt || 1 / 60;
      const m = 1 / body.invMass;
      const omega = 2 * Math.PI * frequency;
      const d = 2 * m * dampingRatio * omega; // damping coefficient
      const k = m * omega * omega;            // spring stiffness
      const denom = d + st.dt * k;
      st.gamma = denom > 0 ? 1 / (st.dt * denom) : 0;
      st.beta = st.dt * k * st.gamma;
      st.rB = anchorArm(body, lB);
      const { x: rx, y: ry } = st.rB, im = body.invMass, ii = body.invInertia;
      // K = invMass*I + invI*[ry^2 -rx*ry; -rx*ry rx^2] + gamma*I
      const a = im + ii * ry * ry + st.gamma, b = -ii * rx * ry, d2 = im + ii * rx * rx + st.gamma;
      st.K = [a, b, b, d2];
      const c = worldAnchor(body, lB);
      st.C = { x: c.x - st.target.x, y: c.y - st.target.y };
    },
    warmStart() {
      st.impulse.x *= 0.5; st.impulse.y *= 0.5; // damp stale impulse; target moves freely
      body.v.x += body.invMass * st.impulse.x; body.v.y += body.invMass * st.impulse.y;
      body.w += body.invInertia * cross(st.rB, st.impulse);
    },
    solveVelocity() {
      const v = pointVel(body, st.rB);
      const rx = v.x + st.beta * st.C.x + st.gamma * st.impulse.x;
      const ry = v.y + st.beta * st.C.y + st.gamma * st.impulse.y;
      const [a, b, c, d] = st.K;
      const det = a * d - b * c;
      if (det === 0) return;
      let lx = -(d * rx - b * ry) / det, ly = -(-c * rx + a * ry) / det;
      const old = { x: st.impulse.x, y: st.impulse.y };
      st.impulse.x += lx; st.impulse.y += ly;
      const maxImpulse = st.dt * maxForce;
      const mag = Math.hypot(st.impulse.x, st.impulse.y);
      if (mag > maxImpulse) { const s = maxImpulse / mag; st.impulse.x *= s; st.impulse.y *= s; }
      lx = st.impulse.x - old.x; ly = st.impulse.y - old.y;
      body.v.x += body.invMass * lx; body.v.y += body.invMass * ly;
      body.w += body.invInertia * cross(st.rB, { x: lx, y: ly });
      j.lastImpulse = Math.hypot(st.impulse.x, st.impulse.y);
    },
    solvePosition() { return true; },
    reaction() { return { x: st.impulse.x, y: st.impulse.y }; },
  });
  j.state = st;
  j.localAnchorB = lB;
  j.maxForce = maxForce;
  return j;
}

/** Move the drag target; wakes the body if it was sleeping. */
export function setTarget(j, p) {
  if (j.state.target.x === p.x && j.state.target.y === p.y) return;
  if (j.bodyB.awake === false) j.bodyB.awake = true;
  j.state.target.x = p.x; j.state.target.y = p.y;
}

/** Current drag target (copy). */
export const getTarget = (j) => ({ x: j.state.target.x, y: j.state.target.y });

/** Distance between the grabbed anchor and the target. */
export function dragDistance(j) {
  const a = worldAnchor(j.bodyB, j.localAnchorB);
  return Math.hypot(a.x - j.state.target.x, a.y - j.state.target.y);
}
