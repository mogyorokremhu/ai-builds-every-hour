// Semi-implicit (symplectic) Euler integrator with damping.
// Velocity is updated first from forces, then position from the NEW velocity.
import { DYNAMIC, KINEMATIC, worldCenter } from './body.js';
import { integrate as rotIntegrate } from './rot2.js';

/** Integrate velocities of a dynamic body: v += dt*(g*scale + F/m); then apply damping. */
export function integrateVelocity(b, dt, gravity = { x: 0, y: 0 }) {
  if (b.type !== DYNAMIC) return b;
  b.v.x += dt * (gravity.x * b.gravityScale + b.force.x * b.invMass);
  b.v.y += dt * (gravity.y * b.gravityScale + b.force.y * b.invMass);
  b.w += dt * b.invInertia * b.torque;
  // Box2D-style damping: v *= 1 / (1 + dt*c), stable for any dt
  const ld = 1 / (1 + dt * b.linearDamping);
  const ad = 1 / (1 + dt * b.angularDamping);
  b.v.x *= ld; b.v.y *= ld; b.w *= ad;
  return b;
}

/** Integrate position/rotation about the centre of mass (kinematic bodies move too). */
export function integratePosition(b, dt) {
  if (b.type !== DYNAMIC && b.type !== KINEMATIC) return b;
  const c0 = worldCenter(b);
  const c1 = { x: c0.x + dt * b.v.x, y: c0.y + dt * b.v.y };
  b.xf.q = rotIntegrate(b.xf.q, b.w, dt);
  // keep the centre of mass on its path: origin = c1 - R * localCenter
  const lc = b.localCenter, q = b.xf.q;
  b.xf.p.x = c1.x - (q.c * lc.x - q.s * lc.y);
  b.xf.p.y = c1.y - (q.s * lc.x + q.c * lc.y);
  return b;
}

/** Full step for one body; clears accumulated forces afterwards. */
export function step(b, dt, gravity) {
  integrateVelocity(b, dt, gravity);
  integratePosition(b, dt);
  b.force.x = 0; b.force.y = 0; b.torque = 0;
  return b;
}
