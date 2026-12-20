// Reverse stepping: a journal of per-instruction undo records, so the debugger can
// run the machine backwards one instruction at a time (exactly, unlike RewindBuffer snapshots).
// Each record stores the CPU/timer state before the step plus only the memory bytes and
// display pixels the step changed. Audio pattern and keypad state are not journaled.

const diff = (before, after) => {
  const out = [];
  for (let i = 0; i < before.length; i++) if (before[i] !== after[i]) out.push(i, before[i]);
  return out; // flat [index, oldValue, index, oldValue, ...]
};

const undoDiff = (buf, d) => {
  for (let i = 0; i < d.length; i += 2) buf[d[i]] = d[i + 1];
};

export class ReverseStepper {
  /** @param {import('./machine.js').Machine} machine @param {number} [capacity=256] instructions that can be undone */
  constructor(machine, capacity = 256) {
    if (!Number.isInteger(capacity) || capacity < 1) throw new RangeError('reverse: capacity must be a positive integer');
    this.machine = machine;
    this.capacity = capacity;
    this.journal = [];
  }

  /** Number of instructions that can currently be undone. */
  get depth() { return this.journal.length; }

  get canGoBack() { return this.journal.length > 0; }

  clear() { this.journal.length = 0; }

  /** Execute one instruction forward while recording how to undo it. Errors leave no record. */
  step() {
    const m = this.machine;
    const { cpu, timers, display } = m;
    const pre = {
      V: Uint8Array.from(cpu.V), I: cpu.I, pc: cpu.pc, sp: cpu.sp, stack: Uint16Array.from(cpu.stack),
      delay: timers.delay, sound: timers.sound, carryMs: timers.carryMs,
      flags: Uint8Array.from(m.flags), cycles: m.cycles, halted: m.halted, vblank: m.vblank,
      waitingForKey: m.waitingForKey, plane: display.plane, hires: display.hires,
    };
    const mem = Uint8Array.from(m.memory.bytes);
    const p0 = Uint8Array.from(display.planes[0]);
    const p1 = Uint8Array.from(display.planes[1]);
    const decoded = m.step(); // may throw: nothing recorded yet
    pre.mem = diff(mem, m.memory.bytes);
    if (display.hires !== pre.hires) {
      pre.screen = { p0, p1 }; // buffers were reallocated: keep the whole old frame
    } else {
      pre.d0 = diff(p0, display.planes[0]);
      pre.d1 = diff(p1, display.planes[1]);
    }
    this.journal.push(pre);
    if (this.journal.length > this.capacity) this.journal.shift();
    return decoded;
  }

  /** Undo the last instruction. Returns false when the journal is empty. */
  stepBack() {
    const rec = this.journal.pop();
    if (!rec) return false;
    const m = this.machine;
    const { cpu, timers, display } = m;
    undoDiff(m.memory.bytes, rec.mem);
    if (rec.screen) {
      display.setHires(rec.hires);
      display.planes[0].set(rec.screen.p0);
      display.planes[1].set(rec.screen.p1);
    } else {
      undoDiff(display.planes[0], rec.d0);
      undoDiff(display.planes[1], rec.d1);
    }
    display.plane = rec.plane;
    display.dirty = true;
    cpu.V.set(rec.V); cpu.I = rec.I; cpu.pc = rec.pc; cpu.sp = rec.sp; cpu.stack.set(rec.stack);
    timers.delay = rec.delay; timers.sound = rec.sound; timers.carryMs = rec.carryMs;
    m.flags.set(rec.flags);
    m.cycles = rec.cycles; m.halted = rec.halted; m.vblank = rec.vblank; m.waitingForKey = rec.waitingForKey;
    m.beeper.set(timers.beeping);
    return true;
  }

  /** Undo up to `n` instructions; returns how many were undone. */
  back(n = 1) {
    let k = 0;
    while (k < n && this.stepBack()) k++;
    return k;
  }

  /** Undo until `until(machine)` is true (checked after each undo), or the journal runs out. Returns count undone. */
  backUntil(until, limit = Infinity) {
    let k = 0;
    while (k < limit && this.stepBack()) {
      k++;
      if (until(this.machine)) break;
    }
    return k;
  }
}
