// Debugger panel: DOM-free view model plus a small DOM binder.
import { Debugger } from './debugger.js';
import { registerSnapshot, hexDump } from './inspector.js';
import { disasmOp } from './disasm.js';
import { formatWatches } from './watches.js';
import { callFrames, formatCallStack } from './callstack.js';

const hex = (n, w) => n.toString(16).toUpperCase().padStart(w, '0');

/** Parse "200", "0x200" or "#200" into a 12-bit address; returns null when invalid. */
export function parseAddress(text) {
  const m = /^\s*(?:0x|#)?([0-9a-f]{1,3})\s*$/i.exec(String(text));
  return m ? parseInt(m[1], 16) : null;
}

/** Disassembly rows around the PC with breakpoint markers. */
export function disasmRows(machine, dbg, before = 3, after = 6) {
  const pc = machine.cpu.pc;
  const start = Math.max(0x200 & 1, pc - before * 2);
  const rows = [];
  for (let i = 0; i < before + after + 1; i++) {
    const addr = start + i * 2;
    if (addr > 0xffe) break;
    const op = machine.memory.readWord(addr);
    rows.push({ addr, op, text: disasmOp(op), current: addr === pc, breakpoint: dbg.breakpoints.has(addr) });
  }
  return rows;
}

/** Everything the panel shows, as plain data. */
export function panelModel(machine, dbg, { memStart = machine.cpu.I, memLength = 64, watches = null, symbols = null } = {}) {
  const snap = registerSnapshot(machine);
  return {
    registers: snap.V.map((v, i) => ({ name: `V${hex(i, 1)}`, value: hex(v, 2) })),
    specials: { I: hex(snap.I, 3), PC: hex(snap.pc, 3), SP: snap.sp, DT: snap.dt, ST: snap.st },
    stack: snap.stack.map((a) => hex(a, 3)),
    frames: callFrames(machine, symbols),
    disasm: disasmRows(machine, dbg),
    breakpoints: dbg.listBreakpoints().map((a) => hex(a, 3)),
    memory: hexDump(machine, memStart & 0xfff, memLength),
    watches: watches ? watches.evaluate(machine) : [],
  };
}

/** Plain-text rendering of the model (used by the panel's <pre> and by tests). */
export function renderPanelText(model) {
  const regs = [0, 8].map((o) => model.registers.slice(o, o + 8).map((r) => `${r.name}=${r.value}`).join(' '));
  const s = model.specials;
  const lines = [...regs, `I=${s.I} PC=${s.PC} SP=${s.SP} DT=${s.DT} ST=${s.ST}`, `stack: ${model.stack.join(' ') || '(empty)'}`, ''];
  for (const r of model.disasm) {
    lines.push(`${r.breakpoint ? '*' : ' '}${r.current ? '>' : ' '} ${hex(r.addr, 3)}: ${hex(r.op, 4)}  ${r.text}`);
  }
  if (model.watches && model.watches.length) lines.push('', 'watches:', formatWatches(model.watches));
  if (model.frames && model.frames.length > 1) lines.push('', 'call stack:', formatCallStack(model.frames));
  lines.push('', model.memory);
  return lines.join('\n');
}

/**
 * Bind a panel to DOM elements: { out, bpInput, bpToggle, step, stepOver }.
 * Returns { refresh, debugger }.
 */
export function bindDebuggerPanel(machine, els, { onStep } = {}) {
  const dbg = new Debugger(machine);
  const refresh = () => { els.out.textContent = renderPanelText(panelModel(machine, dbg)); };
  els.bpToggle?.addEventListener('click', () => {
    const a = parseAddress(els.bpInput.value);
    if (a !== null) dbg.toggleBreakpoint(a);
    refresh();
  });
  els.step?.addEventListener('click', () => { dbg.step(); onStep?.(); refresh(); });
  els.stepOver?.addEventListener('click', () => { dbg.stepOver(); onStep?.(); refresh(); });
  refresh();
  return { refresh, debugger: dbg };
}
