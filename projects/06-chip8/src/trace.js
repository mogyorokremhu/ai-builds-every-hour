// Execution trace: fixed-size ring buffer of the most recent instructions.
import { disasmOp } from './disasm.js';

export class TraceBuffer {
  constructor(machine, capacity = 64) {
    if (!(capacity > 0)) throw new RangeError('capacity must be positive');
    this.machine = machine;
    this.capacity = capacity;
    this.buf = new Array(capacity);
    this.count = 0; // total ever recorded
  }

  /** Record the instruction about to execute at PC (call before machine.step()). */
  record() {
    const m = this.machine;
    const pc = m.cpu.pc;
    const op = m.memory.readWord(pc);
    this.buf[this.count % this.capacity] = { n: this.count, pc, op, text: disasmOp(op), V: Array.from(m.cpu.V), I: m.cpu.I };
    this.count++;
  }

  get length() { return Math.min(this.count, this.capacity); }

  /** Entries oldest -> newest (optionally only the last `n`). */
  entries(n = this.length) {
    const len = this.length;
    n = Math.min(n, len);
    const out = [];
    for (let i = this.count - n; i < this.count; i++) out.push(this.buf[i % this.capacity]);
    return out;
  }

  clear() { this.count = 0; this.buf.fill(undefined); }

  /** Text lines like "#12 0200: 6001  LD V0, 0x01". */
  format(n = this.length) {
    return this.entries(n).map((e) =>
      `#${e.n} ${e.pc.toString(16).padStart(4, '0')}: ${e.op.toString(16).padStart(4, '0')}  ${e.text}`);
  }
}
