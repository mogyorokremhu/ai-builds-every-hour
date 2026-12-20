// Debugger: breakpoints and single-step control on top of a Machine.
import { disasmOp } from './disasm.js';
import { Watchpoints } from './watchpoints.js';
import { TraceBuffer } from './trace.js';
import { compileCondition } from './debugger-expr.js';
import { ReverseStepper } from './reverse.js';

/** Reasons a debugger run can stop. */
export const StopReason = Object.freeze({
  BREAKPOINT: 'breakpoint',
  STEP: 'step',
  LIMIT: 'limit',
  ERROR: 'error',
  WATCH: 'watch',
});

export class Debugger {
  /** @param {import('./machine.js').Machine} machine */
  constructor(machine) {
    this.machine = machine;
    this.breakpoints = new Map(); // address -> { enabled, condition }
    this.watch = new Watchpoints(machine);
    this.trace = null; // set with enableTrace()
    this.reverse = null; // set with enableReverse()
  }

  /** Add (or replace) a breakpoint at `addr`; optional `condition(machine)` must be true to stop. */
  addBreakpoint(addr, condition = null) {
    this.breakpoints.set(addr & 0xfff, { enabled: true, condition });
  }

  /** Add a breakpoint that stops only when the expression text is true, e.g. `V3 == 0x10 && [I] > 2`. */
  addConditionalBreakpoint(addr, text) {
    this.addBreakpoint(addr, compileCondition(text));
  }

  /** Condition source text of the breakpoint at `addr` (null when unconditional or absent). */
  conditionOf(addr) {
    const bp = this.breakpoints.get(addr & 0xfff);
    return bp && bp.condition ? bp.condition.source ?? '(function)' : null;
  }

  removeBreakpoint(addr) {
    return this.breakpoints.delete(addr & 0xfff);
  }

  toggleBreakpoint(addr) {
    addr &= 0xfff;
    if (this.breakpoints.has(addr)) this.breakpoints.delete(addr);
    else this.addBreakpoint(addr);
    return this.breakpoints.has(addr);
  }

  setEnabled(addr, enabled) {
    const bp = this.breakpoints.get(addr & 0xfff);
    if (bp) bp.enabled = !!enabled;
    return !!bp;
  }

  clearBreakpoints() {
    this.breakpoints.clear();
  }

  /** Sorted list of breakpoint addresses. */
  listBreakpoints() {
    return [...this.breakpoints.keys()].sort((a, b) => a - b);
  }

  /** True when an enabled breakpoint at the current PC wants to stop. */
  atBreakpoint() {
    const bp = this.breakpoints.get(this.machine.cpu.pc);
    return !!bp && bp.enabled && (!bp.condition || !!bp.condition(this.machine));
  }

  /** Start recording the last `capacity` executed instructions. */
  enableTrace(capacity = 64) {
    this.trace = new TraceBuffer(this.machine, capacity);
    return this.trace;
  }

  /** One machine step with trace recording. */
  #exec() {
    if (this.trace) this.trace.record();
    if (this.reverse) this.reverse.step();
    else this.machine.step();
  }

  /** Journal executed instructions so stepBack() can undo up to `capacity` of them. */
  enableReverse(capacity = 256) {
    this.reverse = new ReverseStepper(this.machine, capacity);
    return this.reverse;
  }

  /** Undo `n` instructions (needs enableReverse()). Trace entries are dropped to match. Returns how many were undone. */
  stepBack(n = 1) {
    if (!this.reverse) throw new Error('reverse stepping is not enabled (call enableReverse())');
    const k = this.reverse.back(n);
    if (this.trace) this.trace.count = Math.max(0, this.trace.count - k);
    return k;
  }

  /** Execute exactly one instruction (ignores breakpoints). Returns a description of it. */
  step() {
    const m = this.machine;
    const pc = m.cpu.pc;
    const op = m.memory.readWord(pc);
    this.#exec();
    return { pc, op, text: disasmOp(op), reason: StopReason.STEP };
  }

  /**
   * Step over: like step(), but a CALL runs until the subroutine returns
   * (stack depth back to the starting level), a breakpoint hits, or `limit` instructions run.
   */
  stepOver(limit = 100000) {
    const m = this.machine;
    const first = this.step();
    if (first.op >> 12 !== 0x2) return first;
    const depth = m.cpu.sp; // depth after the CALL pushed its return address
    let ran = 0;
    while (m.cpu.sp >= depth && ran < limit) {
      if (this.atBreakpoint()) return { ...first, reason: StopReason.BREAKPOINT, stoppedAt: m.cpu.pc };
      this.#exec();
      ran++;
    }
    return { ...first, reason: ran >= limit ? StopReason.LIMIT : StopReason.STEP };
  }

  /**
   * Run until a breakpoint or `limit` instructions. The instruction sitting on a breakpoint at
   * the start is executed first so "continue" moves off it.
   * Returns { reason, ran, pc, error? }.
   */
  run(limit = 100000) {
    const m = this.machine;
    let ran = 0;
    try {
      this.watch.check(); // reset baselines
      if (limit > 0) {
        this.#exec(); ran++;
        const w = this.watch.check();
        if (w.length) return { reason: StopReason.WATCH, ran, pc: m.cpu.pc, changes: w };
      }
      while (ran < limit) {
        if (this.atBreakpoint()) return { reason: StopReason.BREAKPOINT, ran, pc: m.cpu.pc };
        this.#exec();
        ran++;
        const w = this.watch.check();
        if (w.length) return { reason: StopReason.WATCH, ran, pc: m.cpu.pc, changes: w };
      }
    } catch (error) {
      return { reason: StopReason.ERROR, ran, pc: m.cpu.pc, error };
    }
    return { reason: StopReason.LIMIT, ran, pc: m.cpu.pc };
  }
}
