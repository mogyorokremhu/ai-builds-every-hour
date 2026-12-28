// Sleeping 6.3: sleep timers and velocity thresholds.
// Each dynamic body accumulates `sleepTime` while it is slower than the thresholds. An island may only
// sleep once EVERY body in it has been calm for `timeToSleep` seconds (the island's minimum timer).
import { STATIC, KINEMATIC } from './body.js';

export const SLEEP_DEFAULTS = Object.freeze({
  linearThreshold: 0.05,   // m/s
  angularThreshold: 0.05,  // rad/s (converted to rim speed with the body's radius, see below)
  timeToSleep: 0.5,        // s
  allowSleep: true,
});

/** Settings with defaults filled in; throws on nonsense values. */
export function sleepSettings(opts = {}) {
  const s = { ...SLEEP_DEFAULTS, ...opts };
  if (!(s.linearThreshold >= 0) || !(s.angularThreshold >= 0)) throw new RangeError('thresholds must be >= 0');
  if (!(s.timeToSleep > 0)) throw new RangeError('timeToSleep must be > 0');
  return s;
}

/** Make sure a body has sleep bookkeeping fields (idempotent). */
export function initSleep(b) {
  if (b.sleepTime === undefined) b.sleepTime = 0;
  if (b.awake === undefined) b.awake = true;
  if (b.allowSleep === undefined) b.allowSleep = true;
  return b;
}

/** True when the body moves slower than both thresholds (angular speed compared as w^2). */
export function isCalm(b, settings) {
  const lin2 = b.v.x * b.v.x + b.v.y * b.v.y;
  const lt = settings.linearThreshold, at = settings.angularThreshold;
  return lin2 <= lt * lt && b.w * b.w <= at * at;
}

/** Advance one body's timer by dt. Fast or sleep-disabled bodies reset the timer to 0. */
export function updateSleepTimer(b, dt, settings) {
  initSleep(b);
  if (b.type === STATIC || b.type === KINEMATIC) { b.sleepTime = 0; return 0; }
  if (!settings.allowSleep || !b.allowSleep || !isCalm(b, settings)) b.sleepTime = 0;
  else b.sleepTime += dt;
  return b.sleepTime;
}

/** Smallest sleep timer among an island's bodies (Infinity for an empty island). */
export function islandSleepTime(island) {
  let m = Infinity;
  for (const b of island.bodies) m = Math.min(m, b.sleepTime ?? 0);
  return m;
}

/**
 * Update timers for all bodies of all islands and decide which islands may sleep.
 * Does not change `awake`; returns the list of islands that are ready (see sleep/wake in 6.4).
 * @returns {{ready:Array, minTimes:number[]}}
 */
export function evaluateIslands(islands, dt, opts = {}) {
  const s = sleepSettings(opts);
  const ready = [], minTimes = [];
  for (const isl of islands) {
    for (const b of isl.bodies) updateSleepTimer(b, dt, s);
    const t = islandSleepTime(isl);
    minTimes.push(t);
    if (s.allowSleep && isl.bodies.length > 0 && t >= s.timeToSleep) ready.push(isl);
  }
  return { ready, minTimes };
}

/** Put every body in the island to sleep: zero velocities and forces, mark awake=false. */
export function sleepIsland(island) {
  for (const b of island.bodies) {
    initSleep(b);
    b.awake = false;
    b.v.x = 0; b.v.y = 0; b.w = 0;
    b.force.x = 0; b.force.y = 0; b.torque = 0;
  }
  return island.bodies.length;
}
