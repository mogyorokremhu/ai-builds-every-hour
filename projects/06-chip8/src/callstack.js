// Call-stack view: turns the raw CHIP-8 return-address stack into readable frames.
import { disasmOp } from './disasm.js';

const hex3 = (n) => n.toString(16).toUpperCase().padStart(3, '0');

/**
 * Build call frames (subroutine activations), innermost first.
 * Frame d (0 = outermost program, sp = innermost) has:
 *   entry     address where that subroutine starts (0x200 for the program itself)
 *   where     address currently executing in it (PC for the innermost, the pending CALL otherwise)
 *   callSite  address of the CALL that created it (null for the program)
 *   text      disassembly of that CALL
 * @param {import('./machine.js').Machine} machine
 * @param {Map<number,string>|Record<number,string>|null} symbols optional address -> label names
 */
export function callFrames(machine, symbols = null) {
  const { cpu, memory } = machine;
  const lookup = (a) => (symbols instanceof Map ? symbols.get(a) : symbols ? symbols[a] : undefined);
  const frames = [];
  for (let d = cpu.sp; d >= 0; d--) {
    const callSite = d === 0 ? null : (cpu.stack[d - 1] - 2) & 0xfff;
    const entry = d === 0 ? 0x200 : memory.readWord(callSite) & 0xfff;
    frames.push({
      depth: d,
      entry,
      name: lookup(entry) ?? (d === 0 ? 'main' : `sub_${hex3(entry)}`),
      where: d === cpu.sp ? cpu.pc : (cpu.stack[d] - 2) & 0xfff,
      callSite,
      text: callSite === null ? '' : disasmOp(memory.readWord(callSite)),
    });
  }
  return frames;
}

/** Plain-text backtrace, innermost first, e.g. "#0 sub_240 @ 244 (called at 202: CALL 0x240)". */
export function formatCallStack(frames) {
  return frames.map((f, k) => {
    const caller = f.callSite === null ? '' : ` (called at ${hex3(f.callSite)}: ${f.text})`;
    return `#${k} ${f.name} @ ${hex3(f.where)}${caller}`;
  }).join('\n');
}

/** Number of nested calls currently active. */
export const callDepth = (machine) => machine.cpu.sp;
