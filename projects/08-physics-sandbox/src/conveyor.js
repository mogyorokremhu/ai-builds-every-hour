// Conveyor surfaces: a body's surface moves along its local +x axis at `speed` (m/s) without the body moving.
// The friction pass targets a relative tangential velocity equal to surface(A) - surface(B), so the touching surfaces end up co-moving.
import { rotate } from './rot2.js';
import { dot } from './vec2.js';
import { pointVelocity } from './contact_constraint.js';
import { applyPairImpulse } from './normal_solver.js';

/** Make a body's surface a conveyor. dir is a local direction (default +x); speed may be negative. */
export function setConveyor(body, speed, dir = { x: 1, y: 0 }) {
  const len = Math.hypot(dir.x, dir.y);
  if (!(len > 0)) throw new RangeError('conveyor dir must be non-zero');
  body.conveyor = { speed, dir: { x: dir.x / len, y: dir.y / len } };
  return body.conveyor;
}

export const clearConveyor = (body) => { delete body.conveyor; };
export const isConveyor = (body) => !!body.conveyor && body.conveyor.speed !== 0;

/** World-space surface velocity vector of a body (zero when it is not a conveyor). */
export function surfaceVelocity(body) {
  const c = body.conveyor;
  if (!c) return { x: 0, y: 0 };
  const d = rotate(body.xf.q, c.dir);
  return { x: d.x * c.speed, y: d.y * c.speed };
}

/** Target relative tangential velocity (B minus A, along `tangent`) the friction pass should drive to. */
export function conveyorTarget(bodyA, bodyB, tangent) {
  const a = surfaceVelocity(bodyA), b = surfaceVelocity(bodyB);
  return dot({ x: a.x - b.x, y: a.y - b.y }, tangent);
}

/** Same as solveFrictionOnce, but the friction cone pulls toward the conveyor target instead of zero. */
export function solveConveyorFrictionOnce(contact) {
  const { bodyA, bodyB, tangent: t } = contact;
  const mu = contact.friction ?? 0.5;
  const target = conveyorTarget(bodyA, bodyB, t);
  let maxDelta = 0;
  for (const p of contact.points) {
    const vA = pointVelocity(bodyA, p.rA), vB = pointVelocity(bodyB, p.rB);
    const vt = dot({ x: vB.x - vA.x, y: vB.y - vA.y }, t) - target;
    let lambda = -p.tangentMass * vt;
    const maxF = mu * p.normalImpulse;
    const old = p.tangentImpulse;
    p.tangentImpulse = Math.min(Math.max(old + lambda, -maxF), maxF);
    lambda = p.tangentImpulse - old;
    applyPairImpulse(bodyA, bodyB, p.rA, p.rB, { x: t.x * lambda, y: t.y * lambda });
    maxDelta = Math.max(maxDelta, Math.abs(lambda));
  }
  return maxDelta;
}

/** Top speed a free box reaches on a belt: the belt speed itself (friction can only match it). */
export const beltTerminalSpeed = (speed) => speed;

/** Time for a body of friction mu to reach belt speed from rest, with constant slip acceleration mu*g. */
export function matchTime(speed, mu, g = 9.81) {
  return mu > 0 ? Math.abs(speed) / (mu * g) : Infinity;
}

export function conveyorToJSON(body) {
  return body.conveyor ? { speed: body.conveyor.speed, dir: { ...body.conveyor.dir } } : null;
}
export function conveyorFromJSON(body, j) {
  if (j) setConveyor(body, j.speed, j.dir); else clearConveyor(body);
  return body;
}
