// Code versus data separation for CHIP-8 ROMs.
// Reached bytes (from the CFG) are "code". Every other byte is classified as sprite data
// (pointed at by LD I, nnn), "text/table" data, or "maybe-code" when it decodes as valid opcodes.
import { buildCfg, unreachedRanges } from './cfg.js';
import { disasmOp } from '../disasm.js';

/** True when `op` is a defined CHIP-8/SCHIP/XO-CHIP opcode (the disassembler would not emit `dw`). */
export function isValidOpcode(op) {
  return !disasmOp(op & 0xffff).startsWith('dw ');
}

/** Addresses loaded into I by `LD I, nnn` (0xAnnn) in reached code, with the instruction addresses. */
export function iReferences(cfg) {
  const refs = new Map();
  for (const info of cfg.instructions.values()) {
    if (info.op >> 12 === 0xa) {
      const t = info.op & 0xfff;
      if (!refs.has(t)) refs.set(t, []);
      refs.get(t).push(info.addr);
    }
  }
  return refs;
}

/** Fraction (0..1) of aligned words in bytes[from,to) that are valid opcodes. */
function validRatio(mem, from, to, origin) {
  let ok = 0, total = 0;
  for (let a = from; a + 1 < to; a += 2) {
    total++;
    if (isValidOpcode((mem[a - origin] << 8) | mem[a - origin + 1])) ok++;
  }
  return total ? ok / total : 0;
}

/**
 * Split a range at every I-reference target so each piece starts where a sprite/table starts.
 * Returns [{start,end}] sorted.
 */
function splitAtRefs([from, to], refs) {
  const cuts = [...refs.keys()].filter((t) => t > from && t < to).sort((a, b) => a - b);
  const pts = [from, ...cuts, to];
  const out = [];
  for (let i = 0; i + 1 < pts.length; i++) out.push({ start: pts[i], end: pts[i + 1] });
  return out;
}

/** Split [start,end) into alternating zero runs (>= 2 bytes) and other pieces. */
function splitZeroRuns(piece, mem, origin) {
  const out = [];
  let a = piece.start, cur = a;
  const at = (i) => mem[i - origin];
  while (a < piece.end) {
    if (at(a) === 0) {
      let b = a;
      while (b < piece.end && at(b) === 0) b++;
      if (b - a >= 2) {
        if (cur < a) out.push({ start: cur, end: a });
        out.push({ start: a, end: b });
        cur = b;
      }
      a = b;
    } else a++;
  }
  if (cur < piece.end) out.push({ start: cur, end: piece.end });
  return out;
}

/**
 * Classify every byte of a ROM.
 * @returns {{origin:number,end:number,regions:Array<{start:number,end:number,kind:string,reason:string,refs:number[]}>}}
 * kinds: code | sprite | data | maybe-code | padding
 */
export function separateCodeData(bytes, { origin = 0x200, entries = [origin], cfg = buildCfg(bytes, { origin, entries }) } = {}) {
  const refs = iReferences(cfg);
  const mem = Uint8Array.from(bytes);
  const regions = [];
  const push = (r) => {
    const prev = regions[regions.length - 1];
    if (prev && prev.kind === r.kind && prev.end === r.start && prev.reason === r.reason && r.kind !== 'sprite') prev.end = r.end;
    else regions.push(r);
  };
  // Reached instructions, coalesced into code runs.
  const events = [];
  for (const info of cfg.instructions.values()) events.push({ start: info.addr, end: info.addr + info.len, kind: 'code', reason: 'reached from entry', refs: [] });
  for (const [a, b] of unreachedRanges(cfg)) {
    for (const piece of splitAtRefs([a, b], refs).flatMap((p) => splitZeroRuns(p, mem, origin))) {
      const r = refs.get(piece.start) || [];
      const len = piece.end - piece.start;
      const slice = mem.subarray(piece.start - origin, piece.end - origin);
      let kind, reason;
      if (slice.every((v) => v === 0)) { kind = 'padding'; reason = 'all zero bytes'; }
      else if (r.length) { kind = 'sprite'; reason = `LD I target (${r.length} ref${r.length > 1 ? 's' : ''})`; }
      else if (len >= 4 && len % 2 === 0 && validRatio(mem, piece.start, piece.end, origin) === 1) { kind = 'maybe-code'; reason = 'every word is a valid opcode'; }
      else { kind = 'data'; reason = 'unreferenced and not decodable'; }
      events.push({ ...piece, kind, reason, refs: r });
    }
  }
  events.sort((x, y) => x.start - y.start);
  for (const e of events) push(e);
  return { origin, end: cfg.end, regions };
}

/** Bytes per kind, e.g. {code: 40, sprite: 15, ...}. */
export function summarize(sep) {
  const out = {};
  for (const r of sep.regions) out[r.kind] = (out[r.kind] || 0) + (r.end - r.start);
  return out;
}

/** Per-byte kind lookup function. */
export function kindAt(sep, addr) {
  for (const r of sep.regions) if (addr >= r.start && addr < r.end) return r.kind;
  return null;
}

/** Human-readable region table. */
export function formatSeparation(sep) {
  const h = (n) => '0x' + n.toString(16).toUpperCase().padStart(3, '0');
  const lines = sep.regions.map((r) => `${h(r.start)}-${h(r.end)}  ${String(r.end - r.start).padStart(4)}B  ${r.kind.padEnd(10)} ${r.reason}`);
  const s = summarize(sep);
  lines.push('', Object.entries(s).map(([k, v]) => `${k}: ${v}B`).join('  '));
  return lines.join('\n');
}
