// Joints 7.1: base joint + solver hooks.
// A joint connects two bodies. Concrete joints (distance, revolute, ...) supply the four hooks:
//   initVelocity(dt)   cache effective masses / bias for this step
//   warmStart()        re-apply last step's accumulated impulse
//   solveVelocity(dt)  one velocity iteration
//   solvePosition()    one position iteration, returns true when the error is within slop
import { apply, applyInv } from './transform.js';
import { worldCenter } from './body.js';
import { STATIC } from './body.js';

export const JOINT_DEFAULTS = Object.freeze({
  collideConnected: false,  // do the two bodies still collide with each other?
  breakForce: Infinity,     // joint breaks when |impulse|/dt exceeds this
  linearSlop: 0.005,
});

let nextJointId = 1;

/** Create a joint object. `hooks` supplies the four solver hooks; missing hooks are no-ops. */
export function createJoint(type, bodyA, bodyB, opts = {}, hooks = {}) {
  if (!bodyA || !bodyB) throw new TypeError('joint needs two bodies');
  if (bodyA === bodyB) throw new Error('joint cannot connect a body to itself');
  const j = {
    id: nextJointId++,
    type,
    bodyA, bodyB,
    collideConnected: opts.collideConnected ?? JOINT_DEFAULTS.collideConnected,
    breakForce: opts.breakForce ?? JOINT_DEFAULTS.breakForce,
    broken: false,
    userData: opts.userData ?? null,
    lastImpulse: 0,
    initVelocity: hooks.initVelocity ?? (() => {}),
    warmStart: hooks.warmStart ?? (() => {}),
    solveVelocity: hooks.solveVelocity ?? (() => {}),
    solvePosition: hooks.solvePosition ?? (() => true),
    reaction: hooks.reaction ?? (() => ({ x: 0, y: 0 })),
  };
  return j;
}

/** Local anchor on a body for a world point. */
export const localAnchor = (body, worldPoint) => applyInv(body.xf, worldPoint);

/** World position of a body-local anchor. */
export const worldAnchor = (body, local) => apply(body.xf, local);

/** Anchor offset from the body's centre of mass, in world orientation (the solver's `r`). */
export function anchorArm(body, local) {
  const c = worldCenter(body);
  const a = apply(body.xf, local);
  return { x: a.x - c.x, y: a.y - c.y };
}

/** A joint is active when at least one of its bodies can move and it hasn't broken. */
export function isActive(j) {
  if (j.broken) return false;
  return j.bodyA.type !== STATIC || j.bodyB.type !== STATIC;
}

/** Container managing joints and driving the solver hooks in the right order. */
export function createJointList() {
  const joints = [];
  const byBody = new Map();
  const link = (b, j) => { if (!byBody.has(b)) byBody.set(b, new Set()); byBody.get(b).add(j); };
  return {
    joints,
    add(j) {
      if (joints.includes(j)) throw new Error('joint already added');
      joints.push(j); link(j.bodyA, j); link(j.bodyB, j);
      return j;
    },
    remove(j) {
      const i = joints.indexOf(j);
      if (i < 0) return false;
      joints.splice(i, 1);
      byBody.get(j.bodyA)?.delete(j); byBody.get(j.bodyB)?.delete(j);
      return true;
    },
    /** Joints touching a body. */
    of(b) { return [...(byBody.get(b) ?? [])]; },
    /** Should a contact between a and b be suppressed because a joint forbids it? */
    shouldCollide(a, b) {
      for (const j of byBody.get(a) ?? []) {
        if (!j.collideConnected && (j.bodyA === b || j.bodyB === b)) return false;
      }
      return true;
    },
    /** Body pairs connected by active joints (edges for island building). */
    edges() { return joints.filter(isActive).map((j) => [j.bodyA, j.bodyB]); },
    /** Run a full joint solve: init, warm start, velocity iterations. */
    solveVelocity(dt, iterations = 8) {
      const active = joints.filter(isActive);
      for (const j of active) j.initVelocity(dt);
      for (const j of active) j.warmStart();
      for (let i = 0; i < iterations; i++) for (const j of active) j.solveVelocity(dt);
      for (const j of active) {
        if (Math.abs(j.lastImpulse) / dt > j.breakForce) j.broken = true;
      }
    },
    /** Position iterations; returns true if every joint is within tolerance. */
    solvePosition(iterations = 3) {
      const active = joints.filter(isActive);
      for (let i = 0; i < iterations; i++) {
        let ok = true;
        for (const j of active) ok = j.solvePosition() && ok;
        if (ok) return true;
      }
      return false;
    },
    /** Joints that broke this step (and removes them). */
    sweepBroken() {
      const out = joints.filter((j) => j.broken);
      for (const j of out) this.remove(j);
      return out;
    },
  };
}
