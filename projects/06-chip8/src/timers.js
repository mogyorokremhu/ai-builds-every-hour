// Delay and sound timers. Both count down at 60 Hz; the sound timer beeps while > 0.
export const TIMER_HZ = 60;
export const TICK_MS = 1000 / TIMER_HZ;

export class Timers {
  constructor() {
    this.reset();
  }

  reset() {
    this.delay = 0;
    this.sound = 0;
    this.carryMs = 0;
  }

  /** True while the buzzer should be sounding. */
  get beeping() { return this.sound > 0; }

  /** Decrement both timers once (one 60 Hz tick). */
  tick() {
    if (this.delay > 0) this.delay--;
    if (this.sound > 0) this.sound--;
  }

  /** Feed elapsed wall-clock milliseconds; runs as many whole ticks as fit. Returns ticks run. */
  advance(ms) {
    if (!(ms >= 0)) throw new RangeError(`bad elapsed time ${ms}`);
    this.carryMs += ms;
    let ticks = 0;
    while (this.carryMs >= TICK_MS - 1e-9) {
      this.carryMs -= TICK_MS;
      this.tick();
      ticks++;
    }
    return ticks;
  }
}
