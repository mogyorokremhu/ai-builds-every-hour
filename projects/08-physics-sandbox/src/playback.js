// Interaction 9.5: pause, single-step and slow-motion controls.
// Wraps the fixed-timestep stepper: scales real frame time by `speed`, can freeze, and can
// advance exactly one (or N) fixed steps while paused.
import { createStepper, advance } from './timestep.js';
import { stepWorld } from './world.js';

export const SPEEDS = [0.1, 0.25, 0.5, 1, 2];

export class Playback {
  /** opts: { dt, maxSteps, speed (default 1), paused (default false) } */
  constructor(opts = {}) {
    this.stepper = createStepper({ dt: opts.dt, maxSteps: opts.maxSteps });
    this.speed = opts.speed ?? 1;
    this.paused = !!opts.paused;
    this.stepsTaken = 0;
  }

  setSpeed(s) {
    if (!(s > 0)) throw new RangeError('speed must be positive');
    this.speed = s;
  }

  /** Move to the next slower (dir < 0) or faster (dir > 0) preset. Returns the new speed. */
  cycleSpeed(dir) {
    let i = SPEEDS.findIndex((v) => v >= this.speed - 1e-9);
    if (i < 0) i = SPEEDS.length - 1;
    i = Math.min(SPEEDS.length - 1, Math.max(0, i + Math.sign(dir)));
    this.speed = SPEEDS[i];
    return this.speed;
  }

  pause() { this.paused = true; }
  resume() { this.paused = false; this.stepper.accumulator = 0; }
  toggle() { if (this.paused) this.resume(); else this.pause(); return this.paused; }

  /** Advance exactly n fixed steps regardless of pause state. Returns steps taken. */
  step(world, n = 1) {
    for (let i = 0; i < n; i++) stepWorld(world, this.stepper.dt);
    this.stepsTaken += n;
    return n;
  }

  /** Call once per rendered frame with real elapsed seconds. Returns steps taken. */
  update(world, frameTime) {
    if (this.paused) return 0;
    const n = advance(this.stepper, world, frameTime * this.speed);
    this.stepsTaken += n;
    return n;
  }

  /** Short HUD label, e.g. "PAUSED" or "x0.25". */
  label() { return this.paused ? 'PAUSED' : `x${this.speed}`; }
}
