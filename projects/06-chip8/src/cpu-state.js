// CHIP-8 CPU state: 16 V registers, I, PC, call stack, SP.
import { PROGRAM_START } from './memory.js';

export const STACK_DEPTH = 16;

export class CpuState {
  constructor() {
    this.V = new Uint8Array(16);
    this.reset();
  }

  /** Clear registers and stack, point PC at the program start. */
  reset() {
    this.V.fill(0);
    this.I = 0;
    this.pc = PROGRAM_START;
    this.sp = 0;
    this.stack = new Uint16Array(STACK_DEPTH);
  }

  #checkReg(x) {
    if (!Number.isInteger(x) || x < 0 || x > 0xf) throw new RangeError(`bad register: ${x}`);
  }

  getV(x) {
    this.#checkReg(x);
    return this.V[x];
  }

  /** Store a value masked to 8 bits. */
  setV(x, value) {
    this.#checkReg(x);
    this.V[x] = value & 0xff;
  }

  /** VF is the flag register; set it to 0 or 1. */
  setFlag(on) {
    this.V[0xf] = on ? 1 : 0;
  }

  setI(value) {
    this.I = value & 0xfff;
  }

  /** XO-CHIP long load: keeps all 16 bits of I (memory accesses above 4 KiB still throw). */
  setILong(value) {
    this.I = value & 0xffff;
  }

  setPc(addr) {
    this.pc = addr & 0xfff;
  }

  /** Advance past one instruction (2 bytes); skips advance twice. */
  advance(count = 1) {
    this.pc = (this.pc + 2 * count) & 0xfff;
  }

  push(addr) {
    if (this.sp >= STACK_DEPTH) throw new Error('stack overflow');
    this.stack[this.sp++] = addr & 0xfff;
  }

  pop() {
    if (this.sp === 0) throw new Error('stack underflow');
    return this.stack[--this.sp];
  }

  /** Plain-object snapshot, handy for tests and the debugger. */
  snapshot() {
    return { V: Array.from(this.V), I: this.I, pc: this.pc, sp: this.sp, stack: Array.from(this.stack.slice(0, this.sp)) };
  }
}
