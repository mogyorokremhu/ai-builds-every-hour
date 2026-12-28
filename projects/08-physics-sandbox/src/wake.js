// Sleeping 6.4: waking on contact, impulse or user action.
// A sleeping body is woken (sleepTime reset, awake=true) when an awake dynamic/kinematic body touches it,
// when an impulse above a threshold hits it, or when user code calls wakeBody (drag, teleport, force).
import { STATIC, KINEMATIC } from './body.js';
import { initSleep } from './sleep.js';

export const WAKE_DEFAULTS = Object.freeze({
  impulseThreshold: 0.01,   // N*s (mass-independent: compared to the impulse magnitude)
  contactSpeed: 0.02,       // m/s relative speed that counts as a "real" touch
});

/** Wake one body. Returns true when it was asleep. Static bodies are never asleep. */
export function wakeBody(b) {
  if (b.type === STATIC) return false;
  initSleep(b);
  const was = !b.awake;
  b.awake = true;
  b.sleepTime = 0;
  return was;
}

/** Wake every body in an island; returns how many were actually asleep. */
export function wakeIsland(island) {
  let n = 0;
  for (const b of island.bodies) if (wakeBody(b)) n++;
  return n;
}

/** True if the body is asleep (static bodies count as not-awake but are never reported sleeping). */
export function isSleeping(b) { return b.type !== STATIC && b.awake === false; }

const isMover = (b) => b.type === KINEMATIC || (b.type !== STATIC && b.awake !== false);
const relSpeed2 = (a, b) => {
  const dx = a.v.x - b.v.x, dy = a.v.y - b.v.y;
  return dx * dx + dy * dy;
};

/**
 * Wake sleeping bodies that are touched by something awake and moving.
 * Contacts are {bodyA, bodyB}. Sleeping-vs-sleeping and sleeping-vs-static contacts do nothing.
 * @returns {Set} bodies that were woken
 */
export function wakeOnContact(contacts, opts = {}) {
  const s = { ...WAKE_DEFAULTS, ...opts };
  const lim = s.contactSpeed * s.contactSpeed;
  const woken = new Set();
  for (const c of contacts) {
    const { bodyA: a, bodyB: b } = c;
    const sa = isSleeping(a), sb = isSleeping(b);
    if (sa === sb) continue;
    const sleeper = sa ? a : b, other = sa ? b : a;
    if (!isMover(other)) continue;
    if (other.type !== KINEMATIC && relSpeed2(sleeper, other) <= lim && !(other.w * other.w > 0)) continue;
    if (wakeBody(sleeper)) woken.add(sleeper);
  }
  return woken;
}

/** Wake a body if an impulse {x,y} is big enough. Returns true if the body is awake afterwards due to it. */
export function wakeOnImpulse(b, impulse, opts = {}) {
  const s = { ...WAKE_DEFAULTS, ...opts };
  if (Math.hypot(impulse.x, impulse.y) < s.impulseThreshold) return false;
  wakeBody(b);
  return true;
}

/**
 * Propagate wake-ups through an island list: if any body in an island is awake after waking,
 * the whole island wakes (an island sleeps and wakes as one unit).
 * @returns {number} bodies woken by propagation
 */
export function propagateWake(islands) {
  let n = 0;
  for (const isl of islands) {
    if (isl.bodies.some((b) => b.awake !== false)) {
      if (isl.bodies.some((b) => b.awake === false)) n += wakeIsland(isl);
    }
  }
  return n;
}

/** User actions (drag, teleport, applyForce) should call this so the body leaves sleep immediately. */
export function userWake(b, { resetVelocity = false } = {}) {
  const was = wakeBody(b);
  if (resetVelocity) { b.v.x = 0; b.v.y = 0; b.w = 0; }
  return was;
}
