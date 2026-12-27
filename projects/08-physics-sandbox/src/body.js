// Body: a rigid body with type (static | dynamic | kinematic), shapes and mass data.
import { xf, apply, applyVector } from './transform.js';
import { massData } from './shapes.js';
import { cross } from './vec2.js';

export const STATIC = 'static';
export const DYNAMIC = 'dynamic';
export const KINEMATIC = 'kinematic';

let nextUid = 1;

/**
 * Create a body. opts: { type, position, angle, linearVelocity, angularVelocity,
 * linearDamping, angularDamping, gravityScale, fixedRotation, shapes, density }
 */
export function createBody(opts = {}) {
  const type = opts.type ?? DYNAMIC;
  if (![STATIC, DYNAMIC, KINEMATIC].includes(type)) throw new TypeError(`bad body type ${type}`);
  const b = {
    uid: nextUid++,
    id: -1, // assigned by the world
    type,
    xf: xf(opts.position ?? { x: 0, y: 0 }, opts.angle ?? 0),
    v: { ...(opts.linearVelocity ?? { x: 0, y: 0 }) },
    w: opts.angularVelocity ?? 0,
    force: { x: 0, y: 0 },
    torque: 0,
    linearDamping: opts.linearDamping ?? 0,
    angularDamping: opts.angularDamping ?? 0,
    gravityScale: opts.gravityScale ?? 1,
    fixedRotation: !!opts.fixedRotation,
    shapes: [],
    mass: 0, invMass: 0, inertia: 0, invInertia: 0,
    localCenter: { x: 0, y: 0 },
    userData: opts.userData ?? null,
  };
  for (const s of opts.shapes ?? []) b.shapes.push({ shape: s, density: opts.density ?? 1 });
  if (type === DYNAMIC) resetMassData(b);
  return b;
}

/** Attach a shape and recompute mass for dynamic bodies. */
export function addShape(b, shape, density = 1) {
  b.shapes.push({ shape, density });
  if (b.type === DYNAMIC) resetMassData(b);
  return b;
}

/** Recompute mass, centre of mass and inertia (about the body origin) from shapes. */
export function resetMassData(b) {
  b.mass = 0; b.invMass = 0; b.inertia = 0; b.invInertia = 0;
  b.localCenter = { x: 0, y: 0 };
  if (b.type !== DYNAMIC) return b;
  let m = 0, cx = 0, cy = 0, I = 0;
  for (const { shape, density } of b.shapes) {
    const md = massData(shape, density);
    m += md.mass; cx += md.mass * md.center.x; cy += md.mass * md.center.y; I += md.inertia;
  }
  if (m > 0) {
    b.mass = m; b.invMass = 1 / m;
    cx /= m; cy /= m;
    // shift inertia from the body origin to the centre of mass
    I -= m * (cx * cx + cy * cy);
    b.localCenter = { x: cx, y: cy };
  } else {
    b.mass = 1; b.invMass = 1; // dynamic body with no shapes behaves as unit mass
  }
  if (I > 0 && !b.fixedRotation) { b.inertia = I; b.invInertia = 1 / I; }
  return b;
}

/** Change the body type and recompute mass; non-dynamic bodies stop responding to forces. */
export function setType(b, type) {
  b.type = type;
  if (type === STATIC) { b.v = { x: 0, y: 0 }; b.w = 0; }
  return resetMassData(b);
}

/** World position of the centre of mass. */
export const worldCenter = (b) => apply(b.xf, b.localCenter);

export function applyForce(b, f, point = null) {
  if (b.type !== DYNAMIC) return;
  b.force.x += f.x; b.force.y += f.y;
  if (point) { const c = worldCenter(b); b.torque += cross({ x: point.x - c.x, y: point.y - c.y }, f); }
}
export function applyTorque(b, t) { if (b.type === DYNAMIC) b.torque += t; }

export function applyImpulse(b, j, point = null) {
  if (b.type !== DYNAMIC) return;
  b.v.x += j.x * b.invMass; b.v.y += j.y * b.invMass;
  if (point) { const c = worldCenter(b); b.w += b.invInertia * cross({ x: point.x - c.x, y: point.y - c.y }, j); }
}

/** Velocity of a world point attached to the body. */
export function pointVelocity(b, p) {
  const c = worldCenter(b);
  const rx = p.x - c.x, ry = p.y - c.y;
  return { x: b.v.x - b.w * ry, y: b.v.y + b.w * rx };
}

export const isDynamic = (b) => b.type === DYNAMIC;
export const isStatic = (b) => b.type === STATIC;
export const clearForces = (b) => { b.force.x = 0; b.force.y = 0; b.torque = 0; };
export const kineticEnergy = (b) => 0.5 * b.mass * (b.v.x ** 2 + b.v.y ** 2) + 0.5 * b.inertia * b.w * b.w;
