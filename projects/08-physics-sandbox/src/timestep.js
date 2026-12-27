// Fixed-timestep accumulator: run physics at a constant dt, render at any rate.
import { stepWorld } from './world.js';

/** Create a stepper. opts: { dt = 1/60, maxSteps = 8 } (maxSteps avoids the spiral of death). */
export function createStepper(opts = {}) {
  const dt = opts.dt ?? 1 / 60;
  if (!(dt > 0)) throw new RangeError('dt must be positive');
  return { dt, maxSteps: opts.maxSteps ?? 8, accumulator: 0, alpha: 0, dropped: 0 };
}

/**
 * Feed real elapsed seconds; steps the world zero or more fixed times.
 * Leftover time stays in the accumulator and becomes `alpha` in [0,1).
 * Returns the number of fixed steps taken.
 */
export function advance(stepper, world, frameTime) {
  if (!(frameTime >= 0)) throw new RangeError('frameTime must be >= 0');
  stepper.accumulator += frameTime;
  let n = 0;
  while (stepper.accumulator >= stepper.dt && n < stepper.maxSteps) {
    stepWorld(world, stepper.dt);
    stepper.accumulator -= stepper.dt;
    n++;
  }
  if (stepper.accumulator >= stepper.dt) { // too far behind: discard whole steps
    const whole = Math.floor(stepper.accumulator / stepper.dt);
    stepper.dropped += whole;
    stepper.accumulator -= whole * stepper.dt;
  }
  stepper.alpha = stepper.accumulator / stepper.dt;
  return n;
}

/** Linearly blend a previous and current value for rendering: prev*(1-alpha)+cur*alpha. */
export const interpolate = (prev, cur, alpha) => prev * (1 - alpha) + cur * alpha;

/** Interpolated render position of a body given its previous-step position. */
export function renderPosition(prevPos, body, alpha) {
  return {
    x: interpolate(prevPos.x, body.xf.p.x, alpha),
    y: interpolate(prevPos.y, body.xf.p.y, alpha),
  };
}
