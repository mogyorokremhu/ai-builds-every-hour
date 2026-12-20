// Control-flow graph recovery for CHIP-8 ROMs (recursive descent from entry points).
import { disasmOp } from '../disasm.js';

const hex = (n) => '0x' + n.toString(16).toUpperCase().padStart(3, '0');

/** Instruction length at `addr` (4 for the XO-CHIP long load F000 NNNN, else 2). */
function lengthAt(mem, addr) {
  return addr + 3 < mem.length && mem[addr] === 0xf0 && mem[addr + 1] === 0x00 ? 4 : 2;
}

/**
 * Classify one instruction: its successors as [{to, kind}].
 * kinds: fall | jump | call | ret-site | skip | noskip. `indirect` marks JP V0,nnn; `terminal` marks RET/EXIT.
 */
export function successors(mem, addr, end) {
  const op = (mem[addr] << 8) | mem[addr + 1];
  const len = lengthAt(mem, addr);
  const next = addr + len;
  const nnn = op & 0xfff;
  const hi = op >> 12;
  const info = { addr, op, len, succ: [], terminal: false, indirect: false };
  const add = (to, kind) => { if (to >= 0 && to < end) info.succ.push({ to, kind }); };
  const skipTo = () => next + (next + 1 < end ? lengthAt(mem, next) : 2);
  if (op === 0x00ee || op === 0x00fd) info.terminal = true;
  else if (hi === 1) add(nnn, 'jump');
  else if (hi === 2) { add(nnn, 'call'); add(next, 'ret-site'); }
  else if (hi === 0xb) info.indirect = true;
  else if ([3, 4, 5, 9].includes(hi) || (hi === 0xe && ((op & 0xff) === 0x9e || (op & 0xff) === 0xa1))) {
    add(next, 'noskip'); add(skipTo(), 'skip');
  } else add(next, 'fall');
  return info;
}

/**
 * Build a control-flow graph.
 * @param {Uint8Array|number[]} bytes ROM bytes loaded at `origin`
 * @returns {{origin:number, end:number, blocks:Map<number,object>, functions:Map<number,number[]>, entries:number[], instructions:Map<number,object>, indirect:number[]}}
 */
export function buildCfg(bytes, { origin = 0x200, entries = [origin] } = {}) {
  const end = origin + bytes.length;
  const mem = { length: end, __proto__: null };
  for (let i = 0; i < bytes.length; i++) mem[origin + i] = bytes[i];
  const instructions = new Map();
  const work = [...entries];
  while (work.length) {
    const a = work.pop();
    if (a < origin || a + 1 >= end || instructions.has(a)) continue;
    const info = successors(mem, a, end);
    instructions.set(a, info);
    for (const s of info.succ) work.push(s.to);
  }
  // Leaders: entries, every non-fall target, and the instruction after any transfer.
  const leaders = new Set(entries.filter((e) => instructions.has(e)));
  for (const info of instructions.values()) {
    const simple = info.succ.length === 1 && (info.succ[0].kind === 'fall');
    if (!simple) for (const s of info.succ) if (instructions.has(s.to)) leaders.add(s.to);
    if (info.succ.length > 1 || info.terminal || info.indirect) {
      const n = info.addr + info.len;
      if (instructions.has(n)) leaders.add(n);
    }
  }
  const blocks = new Map();
  for (const start of [...leaders].sort((a, b) => a - b)) {
    const addrs = [];
    let a = start;
    for (;;) {
      const info = instructions.get(a);
      addrs.push(a);
      const only = info.succ.length === 1 && info.succ[0].kind === 'fall';
      if (!only || leaders.has(a + info.len)) break;
      a += info.len;
    }
    const last = instructions.get(addrs[addrs.length - 1]);
    const succ = last.succ.length === 1 && last.succ[0].kind === 'fall'
      ? [{ to: last.addr + last.len, kind: 'fall' }] : last.succ;
    blocks.set(start, { start, end: last.addr + last.len, addrs, succ, terminal: last.terminal, indirect: last.indirect });
  }
  // Functions: entry points plus CALL targets; membership follows edges except call edges.
  const fnEntries = new Set(entries.filter((e) => blocks.has(e)));
  for (const info of instructions.values()) for (const s of info.succ) if (s.kind === 'call' && blocks.has(s.to)) fnEntries.add(s.to);
  const functions = new Map();
  for (const f of [...fnEntries].sort((a, b) => a - b)) {
    const seen = new Set();
    const st = [f];
    while (st.length) {
      const b = st.pop();
      if (seen.has(b) || !blocks.has(b)) continue;
      seen.add(b);
      for (const s of blocks.get(b).succ) if (s.kind !== 'call') st.push(s.to);
    }
    functions.set(f, [...seen].sort((a, b) => a - b));
  }
  const indirect = [...instructions.values()].filter((i) => i.indirect).map((i) => i.addr);
  return { origin, end, blocks, functions, entries, instructions, indirect };
}

/** Addresses of bytes inside [origin,end) never reached by the graph. */
export function unreachedRanges(cfg) {
  const out = [];
  let a = cfg.origin, from = -1;
  while (a < cfg.end) {
    const i = cfg.instructions.get(a);
    if (i) { if (from >= 0) { out.push([from, a]); from = -1; } a += i.len; }
    else { if (from < 0) from = a; a += 1; }
  }
  if (from >= 0) out.push([from, cfg.end]);
  return out;
}

/** Plain-text rendering of the graph, one block per paragraph. */
export function formatCfg(cfg, bytes) {
  const lines = [];
  for (const b of cfg.blocks.values()) {
    lines.push(`block ${hex(b.start)}-${hex(b.end)}${cfg.functions.has(b.start) ? '  (function)' : ''}`);
    for (const a of b.addrs) {
      const i = cfg.instructions.get(a);
      const next = i.len === 4 ? (bytes[a - cfg.origin + 2] << 8) | bytes[a - cfg.origin + 3] : undefined;
      lines.push(`  ${hex(a)}  ${disasmOp(i.op, next)}`);
    }
    const tail = b.succ.map((s) => `${s.kind}→${hex(s.to)}`);
    if (b.terminal) tail.push('end');
    if (b.indirect) tail.push('indirect');
    lines.push(`  => ${tail.join(', ') || 'none'}`, '');
  }
  return lines.join('\n');
}

/** Graphviz DOT output. */
export function toDot(cfg) {
  const out = ['digraph cfg {', '  node [shape=box fontname=monospace];'];
  for (const b of cfg.blocks.values()) out.push(`  b${b.start} [label="${hex(b.start)}\\n${b.addrs.length} ops"];`);
  for (const b of cfg.blocks.values()) for (const s of b.succ) if (cfg.blocks.has(s.to)) out.push(`  b${b.start} -> b${s.to} [label="${s.kind}"];`);
  out.push('}');
  return out.join('\n');
}
