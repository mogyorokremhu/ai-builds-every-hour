// Rewind buffer: a fixed-size ring of save states taken every `interval` cycles,
// so a player can step the machine backwards in time.
import { saveState, loadState } from './savestate.js';

export class RewindBuffer {
  /**
   * @param {object} opts
   * @param {number} [opts.capacity=300] max snapshots kept (oldest dropped first)
   * @param {number} [opts.interval=500] cycles between automatic snapshots
   */
  constructor({ capacity = 300, interval = 500 } = {}) {
    if (!Number.isInteger(capacity) || capacity < 1) throw new RangeError('rewind: capacity must be a positive integer');
    if (!Number.isInteger(interval) || interval < 1) throw new RangeError('rewind: interval must be a positive integer');
    this.capacity = capacity;
    this.interval = interval;
    this.slots = new Array(capacity).fill(null);
    this.head = 0; // next write position
    this.size = 0;
    this.lastCycles = -Infinity;
  }

  /** Store a snapshot of the machine right now. */
  capture(machine) {
    this.slots[this.head] = saveState(machine);
    this.head = (this.head + 1) % this.capacity;
    this.size = Math.min(this.size + 1, this.capacity);
    this.lastCycles = machine.cycles;
  }

  /** Capture only if at least `interval` cycles passed since the last snapshot. Returns true if captured. */
  tick(machine) {
    if (machine.cycles - this.lastCycles < this.interval && machine.cycles >= this.lastCycles) return false;
    this.capture(machine);
    return true;
  }

  /** Run `count` cycles on the machine, snapshotting along the way. Returns cycles executed. */
  run(machine, count) {
    let done = 0;
    while (done < count) {
      this.tick(machine);
      const chunk = Math.min(this.interval, count - done);
      machine.run(chunk);
      done += chunk;
    }
    this.tick(machine);
    return done;
  }

  /** Cycle counts of stored snapshots, oldest first. */
  history() {
    const out = [];
    for (let i = 0; i < this.size; i++) {
      out.push(this.slots[(this.head - this.size + i + this.capacity * 2) % this.capacity].cycles);
    }
    return out;
  }

  /** Restore the newest snapshot that is strictly older than the machine's current cycle. Returns false if none. */
  rewind(machine) {
    while (this.size > 0) {
      const idx = (this.head - 1 + this.capacity) % this.capacity;
      const snap = this.slots[idx];
      this.slots[idx] = null;
      this.head = idx;
      this.size--;
      if (snap.cycles < machine.cycles) {
        loadState(machine, snap);
        this.lastCycles = snap.cycles;
        return true;
      }
    }
    return false;
  }

  /** Rewind up to `n` times; returns how many steps were actually taken. */
  rewindSteps(machine, n) {
    let taken = 0;
    while (taken < n && this.rewind(machine)) taken++;
    return taken;
  }

  clear() {
    this.slots.fill(null);
    this.head = 0;
    this.size = 0;
    this.lastCycles = -Infinity;
  }
}
