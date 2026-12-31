// Phase 15.2: substepping option. Split one frame step into n smaller steps so fast bodies travel less per step.
import { stepWorld } from './world.js';
import { discreteDetector } from './tunneling_suite.js';

/** Step the world n times with dt/n each (n >= 1). Calls onSubstep(i, n) after each if given. */
export function stepSubsteps(world, dt, n = 1, onSubstep = null) {
  if (!(dt > 0)) throw new RangeError('dt must be positive');
  if (!Number.isInteger(n) || n < 1) throw new RangeError('n must be a positive integer');
  const h = dt / n;
  for (let i = 0; i < n; i++) {
    stepWorld(world, h);
    if (onSubstep) onSubstep(i, n);
  }
  return world;
}

/** Smallest substep count so that maxSpeed * dt / n <= maxTravel, clamped to [1, cap]. */
export function autoSubsteps(maxSpeed, dt, maxTravel, cap = 16) {
  if (!(maxTravel > 0)) throw new RangeError('maxTravel must be positive');
  const need = Math.ceil((Math.abs(maxSpeed) * dt) / maxTravel);
  return Math.min(cap, Math.max(1, need));
}

/** Largest speed among the world's bodies (uses body.v if present). */
export function maxBodySpeed(world) {
  let m = 0;
  for (const b of world.bodies) if (b.v) m = Math.max(m, Math.hypot(b.v.x, b.v.y));
  return m;
}

/** Adaptive step: choose n from current speeds, then substep. Returns the n used. */
export function stepAdaptive(world, dt, maxTravel, cap = 16) {
  const n = autoSubsteps(maxBodySpeed(world), dt, maxTravel, cap);
  stepSubsteps(world, dt, n);
  return n;
}

/** Wrap a detector so each frame step is tested as n consecutive sub-segments. */
export function substepDetector(n, base = discreteDetector) {
  if (!Number.isInteger(n) || n < 1) throw new RangeError('n must be a positive integer');
  return (from, to, r, wall) => {
    for (let i = 0; i < n; i++) {
      const a = { x: from.x + ((to.x - from.x) * i) / n, y: from.y + ((to.y - from.y) * i) / n };
      const b = { x: from.x + ((to.x - from.x) * (i + 1)) / n, y: from.y + ((to.y - from.y) * (i + 1)) / n };
      if (base(a, b, r, wall)) return true;
    }
    return false;
  };
}
