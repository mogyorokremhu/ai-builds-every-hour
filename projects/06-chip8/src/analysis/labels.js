// Label inference: names for jump/call/data targets so disassembly reads like source.
import { buildCfg } from './cfg.js';
import { disasmOp } from '../disasm.js';

const hex3 = (n) => n.toString(16).toUpperCase().padStart(3, '0');
const h = (n, w = 3) => '0x' + n.toString(16).toUpperCase().padStart(w, '0');

/**
 * Infer labels from a CFG.
 * Names: `main` (entry), `sub_XXX` (CALL targets), `loop_XXX` (backward jump/skip targets),
 * `L_XXX` (other jump/skip targets), `data_XXX` (LD I,nnn targets that are not code).
 * @returns {Map<number,{name:string,kind:string,refs:number[]}>} sorted by address
 */
export function inferLabels(cfg, { origin = cfg.origin } = {}) {
  const found = new Map();
  const note = (addr, kind, from) => {
    if (addr < cfg.origin || addr >= cfg.end) return;
    const prev = found.get(addr) ?? { kind, refs: [] };
    const rank = { entry: 0, call: 1, loop: 2, jump: 3, data: 4 };
    if (rank[kind] < rank[prev.kind]) prev.kind = kind;
    if (from !== undefined) prev.refs.push(from);
    found.set(addr, prev);
  };
  for (const e of cfg.entries) note(e, 'entry');
  for (const info of cfg.instructions.values()) {
    for (const s of info.succ) {
      if (s.kind === 'call') note(s.to, 'call', info.addr);
      else if (s.kind === 'jump' || s.kind === 'skip') note(s.to, s.to <= info.addr ? 'loop' : 'jump', info.addr);
    }
    const hi = info.op >> 12;
    if (hi === 0xa) note(info.op & 0xfff, cfg.instructions.has(info.op & 0xfff) ? 'jump' : 'data', info.addr);
  }
  const names = { entry: () => 'main', call: (a) => `sub_${hex3(a)}`, loop: (a) => `loop_${hex3(a)}`, jump: (a) => `L_${hex3(a)}`, data: (a) => `data_${hex3(a)}` };
  const out = new Map();
  for (const a of [...found.keys()].sort((x, y) => x - y)) {
    const f = found.get(a);
    out.set(a, { name: names[f.kind](a), kind: f.kind, refs: [...new Set(f.refs)].sort((x, y) => x - y) });
  }
  return out;
}

/** Rewrite the address operand of JP/CALL/LD I with a label name when one exists. */
export function labelledOp(op, labels, next) {
  const hi = op >> 12;
  const nnn = op & 0xfff;
  const l = labels.get(nnn);
  if (l && (hi === 1 || hi === 2)) return `${hi === 1 ? 'JP' : 'CALL'} ${l.name}`;
  if (l && hi === 0xa) return `LD I, ${l.name}`;
  return disasmOp(op, next);
}

/**
 * Disassemble a ROM with inferred labels. Unreached bytes become `db` lines under their data label.
 * Output re-assembles with the project assembler.
 * @param {Uint8Array|number[]} bytes
 * @returns {string}
 */
export function disassembleWithLabels(bytes, { origin = 0x200, entries = [origin] } = {}) {
  const cfg = buildCfg(bytes, { origin, entries });
  const labels = inferLabels(cfg);
  const lines = [];
  let a = origin;
  const end = origin + bytes.length;
  while (a < end) {
    const l = labels.get(a);
    if (l) lines.push(`${l.name}:`);
    const info = cfg.instructions.get(a);
    if (info) {
      const next = info.len === 4 ? (bytes[a - origin + 2] << 8) | bytes[a - origin + 3] : undefined;
      lines.push(`  ${labelledOp(info.op, labels, next)}`);
      a += info.len;
    } else {
      // gather raw bytes up to the next label or instruction
      const run = [];
      while (a < end && !cfg.instructions.has(a) && (run.length === 0 || !labels.has(a)) && run.length < 8) run.push(bytes[a++ - origin]);
      lines.push(`  db ${run.map((v) => h(v, 2)).join(', ')}`);
    }
  }
  return lines.join('\n') + '\n';
}
