// Phase 15.4: speculative contacts. A contact is created while shapes are still apart (gap > 0) whenever they could
// touch during this step. Its constraint only forbids approaching faster than gap/dt, so the body is slowed to
// arrive exactly at the surface instead of tunnelling through; separating bodies are left untouched.
import { circleBoxGap, circleBoxNormal } from './toi.js';

/** Closing speed of velocity v along unit normal n pointing from the obstacle to the body (positive = approaching). */
export const closingSpeed = (v, n) => -(v.x * n.x + v.y * n.y);

/**
 * Clamp a velocity so it cannot close more than `gap` in time dt. gap <= 0 acts like a normal contact (no approach).
 * Returns a new velocity plus the impulse-free correction that was applied.
 */
export function speculativeVelocity(v, n, gap, dt) {
  const closing = closingSpeed(v, n);
  const allowed = Math.max(gap, 0) / dt;
  if (closing <= allowed) return { v: { x: v.x, y: v.y }, removed: 0 };
  const removed = closing - allowed;
  return { v: { x: v.x + n.x * removed, y: v.y + n.y * removed }, removed };
}

/** Does a circle at p with velocity v need a speculative contact against the box this step? */
export function needsSpeculative(p, v, r, box, dt, margin = 0) {
  const gap = circleBoxGap(p, r, box);
  const n = circleBoxNormal(p, box);
  return gap <= closingSpeed(v, n) * dt + margin && closingSpeed(v, n) > 0 || gap <= 0;
}

/**
 * Advance a circle {p, v, r} one step against static boxes using speculative contacts, then integrate position.
 * Restitution e bounces the removed velocity back when the contact is real (gap <= 0 after the move).
 * @returns {{contacts:number, hit:boolean}}
 */
export function stepCircleSpeculative(c, boxes, dt, { restitution = 0, margin = 0 } = {}) {
  let contacts = 0, hit = false;
  for (const box of boxes) {
    const gap = circleBoxGap(c.p, c.r, box);
    const n = circleBoxNormal(c.p, box);
    if (!(gap <= closingSpeed(c.v, n) * dt + margin)) continue;
    contacts++;
    const res = speculativeVelocity(c.v, n, gap, dt);
    if (res.removed > 0) {
      const arrives = gap <= closingSpeed(c.v, n) * dt;
      c.v = res.v;
      if (arrives && restitution > 0 && gap <= 1e-9) { c.v = { x: c.v.x + n.x * res.removed * restitution, y: c.v.y + n.y * res.removed * restitution }; hit = true; }
      else if (arrives) hit = true;
    }
  }
  c.p = { x: c.p.x + c.v.x * dt, y: c.p.y + c.v.y * dt };
  return { contacts, hit };
}

/**
 * Detector for the tunneling suite: the step is flagged when a speculative contact would be created
 * (the circle could reach the wall during the step along its travel direction).
 */
export function speculativeDetector(from, to, r, wall) {
  const dt = 1, v = { x: to.x - from.x, y: to.y - from.y };
  const gap = circleBoxGap(from, r, wall);
  if (gap <= 0) return true;
  const n = circleBoxNormal(from, wall);
  return gap <= closingSpeed(v, n) * dt;
}
