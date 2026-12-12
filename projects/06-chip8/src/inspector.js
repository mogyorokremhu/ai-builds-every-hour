// Inspector: formatted views of registers, stack and memory for a Machine.
import { disasmOp } from './disasm.js';

const hex = (n, w) => n.toString(16).toUpperCase().padStart(w, '0');

/** Snapshot of CPU registers as plain data. */
export function registerSnapshot(machine) {
  const { cpu, timers } = machine;
  return {
    V: Array.from(cpu.V),
    I: cpu.I,
    pc: cpu.pc,
    sp: cpu.sp,
    stack: Array.from(cpu.stack.slice(0, cpu.sp)),
    dt: timers?.delay ?? 0,
    st: timers?.sound ?? 0,
  };
}

/** Multi-line text dump of registers: V0-VF in two rows, I, PC, SP, stack, next instruction. */
export function formatRegisters(machine) {
  const s = registerSnapshot(machine);
  const row = (from) =>
    s.V.slice(from, from + 8).map((v, i) => `V${(from + i).toString(16).toUpperCase()}=${hex(v, 2)}`).join(' ');
  const op = machine.memory.readWord(s.pc);
  const stack = s.stack.length ? s.stack.map((a) => '0x' + hex(a, 3)).join(' ') : '(empty)';
  return [
    row(0),
    row(8),
    `I=${hex(s.I, 3)} PC=${hex(s.pc, 3)} SP=${s.sp} DT=${hex(s.dt, 2)} ST=${hex(s.st, 2)}`,
    `stack: ${stack}`,
    `next: ${hex(s.pc, 3)}: ${hex(op, 4)}  ${disasmOp(op)}`,
  ].join('\n');
}

/** Hex dump of memory: `addr  16 bytes  |ascii|`. Range is clamped to 0..0xFFF. */
export function hexDump(machine, start = 0, length = 64, width = 16) {
  const bytes = machine.memory.bytes;
  const end = Math.min(start + length, bytes.length);
  const lines = [];
  for (let a = Math.max(0, start); a < end; a += width) {
    const chunk = Array.from(bytes.slice(a, Math.min(a + width, end)));
    const h = chunk.map((b) => hex(b, 2)).join(' ').padEnd(width * 3 - 1);
    const t = chunk.map((b) => (b >= 32 && b < 127 ? String.fromCharCode(b) : '.')).join('');
    lines.push(`${hex(a, 3)}  ${h}  |${t}|`);
  }
  return lines.join('\n');
}

/** Show the sprite at memory[addr..addr+rows) as rows of '#' and '.'. */
export function spriteView(machine, addr, rows = 5) {
  const out = [];
  for (let r = 0; r < rows; r++) {
    const b = machine.memory.read((addr + r) & 0xfff);
    out.push(Array.from({ length: 8 }, (_, i) => ((b >> (7 - i)) & 1 ? '#' : '.')).join(''));
  }
  return out.join('\n');
}

/** Compare two register snapshots; returns lines like `V3: 01 -> 05`. */
export function diffRegisters(before, after) {
  const out = [];
  before.V.forEach((v, i) => {
    if (v !== after.V[i]) out.push(`V${i.toString(16).toUpperCase()}: ${hex(v, 2)} -> ${hex(after.V[i], 2)}`);
  });
  for (const k of ['I', 'pc', 'sp', 'dt', 'st']) {
    if (before[k] !== after[k]) out.push(`${k.toUpperCase()}: ${hex(before[k], 3)} -> ${hex(after[k], 3)}`);
  }
  return out;
}

/** Disassemble `count` instructions starting at addr, marking the PC with `>`. */
export function nearPc(machine, count = 5, from = machine.cpu.pc) {
  const lines = [];
  for (let i = 0; i < count; i++) {
    const a = from + i * 2;
    if (a > 0xffe) break;
    const op = machine.memory.readWord(a);
    lines.push(`${a === machine.cpu.pc ? '>' : ' '} ${hex(a, 3)}: ${hex(op, 4)}  ${disasmOp(op)}`);
  }
  return lines.join('\n');
}
