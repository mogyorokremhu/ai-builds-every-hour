// Two-pass CHIP-8 assembler core: label resolution plus db / dw / org / equ directives.
import { tokenizeLine, parseNumber, AsmError } from './tokenizer.js';
import { findForm, INSTRUCTION_SIZE } from './mnemonics.js';

export const DEFAULT_ORIGIN = 0x200;
const MEMORY_SIZE = 0x1000;

/** Rewrite `NAME equ expr` (no colon) into `NAME: EQU expr` so the tokenizer sees a label. */
function normalizeEqu(src) {
  const m = /^\s*([A-Za-z_.][\w.]*)\s+equ\s+(.+)$/i.exec(src);
  return m ? `${m[1]}: EQU ${m[2]}` : src;
}

/** Evaluate `term (+|- term)*` where a term is a number, a symbol or `$` (current address). */
export function evalExpr(text, symbols, line, here = 0) {
  const parts = text.trim().match(/[+-]?\s*[^+-]+/g);
  if (!parts) throw new AsmError('empty expression', line);
  let total = 0;
  for (const [i, part] of parts.entries()) {
    const sign = part.trim().startsWith('-') ? -1 : 1;
    const term = part.replace(/^[+-]\s*/, '').trim();
    if (i > 0 && !/^[+-]/.test(part.trim())) throw new AsmError(`bad expression "${text}"`, line);
    let v = term === '$' ? here : parseNumber(term);
    if (v === null) {
      if (!symbols.has(term)) throw new AsmError(`undefined symbol "${term}"`, line);
      v = symbols.get(term);
    }
    total += sign * v;
  }
  return total;
}

/** Bytes produced by a db/dw item list (strings expand to one byte per character). */
function dataBytes(name, raw, symbols, line, here) {
  const out = [];
  for (const item of raw) {
    if (name === 'DB' && /^".*"$/.test(item)) {
      for (const ch of item.slice(1, -1)) {
        if (ch.charCodeAt(0) > 255) throw new AsmError(`character "${ch}" does not fit in a byte`, line);
        out.push(ch.charCodeAt(0));
      }
      continue;
    }
    const v = evalExpr(item, symbols, line, here);
    if (name === 'DB') {
      if (v < -128 || v > 255) throw new AsmError(`db value ${v} out of byte range`, line);
      out.push(v & 0xff);
    } else {
      if (v < -32768 || v > 0xffff) throw new AsmError(`dw value ${v} out of word range`, line);
      out.push((v >> 8) & 0xff, v & 0xff);
    }
  }
  return out;
}

function dataSize(name, raw, line) {
  let n = 0;
  for (const item of raw) {
    if (name === 'DB' && /^".*"$/.test(item)) n += [...item.slice(1, -1)].length;
    else n += name === 'DB' ? 1 : 2;
  }
  return n;
}

function maxValue(base) {
  const hi = base >> 12;
  if ([3, 4, 6, 7, 0xc].includes(hi)) return 0xff;
  if (hi === 0xd) return 0xf;
  return 0xfff;
}

/**
 * Assemble source text.
 * @returns {{origin:number, bytes:Uint8Array, symbols:Map<string,number>, listing:object[]}}
 */
export function assemble(source, { origin = DEFAULT_ORIGIN } = {}) {
  const lines = source.split(/\r?\n/).map((l, i) => tokenizeLine(normalizeEqu(l), i + 1));
  const symbols = new Map();
  const define = (name, value, line) => {
    if (symbols.has(name)) throw new AsmError(`duplicate symbol "${name}"`, line);
    symbols.set(name, value);
  };

  // Pass 1: assign addresses, collect labels and constants.
  let pc = origin;
  const placed = [];
  for (const t of lines) {
    if (t.directive && t.name === 'EQU') {
      let name = t.label;
      let expr = t.raw[0];
      if (!name) { name = t.raw[0]; expr = t.raw[1]; }
      if (!name || expr === undefined) throw new AsmError('equ needs a name and a value', t.line);
      define(name, evalExpr(expr, symbols, t.line, pc), t.line);
      continue;
    }
    if (t.label) define(t.label, pc, t.line);
    if (!t.name) continue;
    if (t.directive) {
      if (t.name === 'ORG') {
        if (t.raw.length !== 1) throw new AsmError('org takes one address', t.line);
        const addr = evalExpr(t.raw[0], symbols, t.line, pc);
        if (addr < pc) throw new AsmError(`org 0x${addr.toString(16)} moves backwards`, t.line);
        if (addr >= MEMORY_SIZE) throw new AsmError('org beyond 4 KiB memory', t.line);
        placed.push({ t, addr: pc, size: addr - pc, pad: true });
        pc = addr;
      } else {
        const size = dataSize(t.name, t.raw, t.line);
        placed.push({ t, addr: pc, size });
        pc += size;
      }
    } else {
      const size = t.name === 'LDL' ? 2 * INSTRUCTION_SIZE : INSTRUCTION_SIZE;
      placed.push({ t, addr: pc, size });
      pc += size;
    }
    if (pc > MEMORY_SIZE) throw new AsmError('program does not fit in 4 KiB memory', t.line);
  }

  // Pass 2: emit bytes now that every symbol is known.
  const bytes = new Uint8Array(pc - origin);
  const listing = [];
  for (const { t, addr, size, pad } of placed) {
    let emitted;
    if (pad) emitted = new Array(size).fill(0);
    else if (t.directive) emitted = dataBytes(t.name, t.raw, symbols, t.line, addr);
    else emitted = [...encodeInstruction(t, symbols)];
    bytes.set(emitted, addr - origin);
    listing.push({ line: t.line, addr, bytes: emitted, text: t.name + (t.raw.length ? ' ' + t.raw.join(', ') : '') });
  }
  return { origin, bytes, symbols, listing };
}

function encodeInstruction(t, symbols) {
  const f = findForm(t.name, t.operands);
  if (!f) throw new AsmError(`no form of ${t.name} matches these operands`, t.line);
  const args = t.operands.map((op) => {
    if (op.kind === 'reg') return op.value;
    if (op.kind === 'num') return op.value;
    if (op.kind === 'ident') {
      if (!symbols.has(op.value)) throw new AsmError(`undefined symbol "${op.value}"`, t.line);
      return symbols.get(op.value);
    }
    return 0;
  });
  if (t.name === 'LDL') {
    if (args[1] < 0 || args[1] > 0xffff) throw new AsmError(`value ${args[1]} out of range for LDL (max 65535)`, t.line);
    return [0xf0, 0x00, (args[1] >> 8) & 0xff, args[1] & 0xff];
  }
  const vals = f.pattern.map((a, i) => (a === 'val' ? args[i] : null));
  const limit = maxValue(f.encode(args.map((a, i) => (vals[i] === null ? a : 0))) ?? 0);
  vals.forEach((v) => {
    if (v !== null && (v < 0 || v > limit)) throw new AsmError(`value ${v} out of range for ${t.name} (max ${limit})`, t.line);
  });
  const word = f.encode(args);
  if (word === null) throw new AsmError(`${t.name} form requires V0`, t.line);
  return [(word >> 8) & 0xff, word & 0xff];
}
