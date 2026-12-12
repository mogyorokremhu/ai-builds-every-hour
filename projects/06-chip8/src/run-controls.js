// Speed / pause / step controller, independent of the DOM.
export const SPEEDS = [60, 150, 300, 600, 1200, 2400];

export class RunControls {
  constructor(machine, { cyclesPerSecond = 600 } = {}) {
    this.machine = machine;
    this.cyclesPerSecond = cyclesPerSecond;
    this.paused = false;
    this.carry = 0; // fractional cycles carried between frames
  }

  setSpeed(cps) {
    if (!(cps > 0)) throw new RangeError('speed must be positive');
    this.cyclesPerSecond = cps;
  }

  faster() {
    const next = SPEEDS.find((s) => s > this.cyclesPerSecond);
    if (next) this.cyclesPerSecond = next;
    return this.cyclesPerSecond;
  }

  slower() {
    const prev = [...SPEEDS].reverse().find((s) => s < this.cyclesPerSecond);
    if (prev) this.cyclesPerSecond = prev;
    return this.cyclesPerSecond;
  }

  pause() { this.paused = true; }
  resume() { this.paused = false; }
  toggle() { this.paused = !this.paused; return this.paused; }

  /** Execute exactly one instruction (pauses first). Returns the decoded instruction. */
  stepOnce() {
    this.paused = true;
    return this.machine.step();
  }

  /** Advance by `dtMs` of wall time unless paused. Returns instructions executed. */
  tick(dtMs) {
    if (this.paused) return 0;
    this.carry += (this.cyclesPerSecond * dtMs) / 1000;
    const n = Math.floor(this.carry);
    this.carry -= n;
    for (let i = 0; i < n; i++) this.machine.step();
    this.machine.advanceTime(dtMs);
    return n;
  }
}
