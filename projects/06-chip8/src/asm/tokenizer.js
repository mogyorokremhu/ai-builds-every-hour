// Assembler tokenizer: turns one source line into label / mnemonic / operands.
export class AsmError extends Error {
  constructor(message, line) {
    super(`line ${line}: ${message}`);
    this.name = 'AsmError';
    this.line = line;
  }
}

import { looksLikeExpression } from './expr.js';

const SPECIALS = new Set(['I', 'DT', 'ST', 'K', 'F', 'HF', 'B', 'R']);

/** Parse a number literal: 123, 0x1F, $1F, 0b101, %101. Returns null if not numeric. */
export function parseNumber(text) {
  let m;
  if ((m = /^(?:0x|\$)([0-9a-f]+)$/i.exec(text))) return parseInt(m[1], 16);
  if ((m = /^(?:0b|%)([01]+)$/i.exec(text))) return parseInt(m[1], 2);
  if (/^\d+$/.test(text)) return parseInt(text, 10);
  return null;
}

/** Classify one operand string into {kind, value}. Kinds: reg, special, indirect, num, ident. */
export function parseOperand(text, line) {
  const t = text.trim();
  if (!t) throw new AsmError('empty operand', line);
  if (/^\[\s*I\s*\]$/i.test(t)) return { kind: 'indirect', value: 'I' };
  let m = /^V([0-9a-f])$/i.exec(t);
  if (m) return { kind: 'reg', value: parseInt(m[1], 16) };
  if (SPECIALS.has(t.toUpperCase())) return { kind: 'special', value: t.toUpperCase() };
  const n = parseNumber(t);
  if (n !== null) return { kind: 'num', value: n };
  if (/^[A-Za-z_.][\w.]*$/.test(t)) return { kind: 'ident', value: t };
  if (t === '$' || looksLikeExpression(t)) return { kind: 'expr', value: t };
  throw new AsmError(`bad operand "${t}"`, line);
}

function stripComment(src) {
  let inStr = false;
  for (let i = 0; i < src.length; i++) {
    const c = src[i];
    if (c === '"') inStr = !inStr;
    else if (c === ';' && !inStr) return src.slice(0, i);
  }
  return src;
}

/**
 * Tokenize a single line.
 * @returns {{line:number, label:string|null, name:string|null, directive:boolean, operands:object[], raw:string[]}}
 */
export function tokenizeLine(src, line = 1) {
  let text = stripComment(src).trim();
  let label = null;
  const lm = /^([A-Za-z_.][\w.]*):\s*/.exec(text);
  if (lm) {
    label = lm[1];
    text = text.slice(lm[0].length);
  }
  if (!text) return { line, label, name: null, directive: false, operands: [], raw: [] };
  const nm = /^(\.?[A-Za-z_][\w]*)\s*(.*)$/.exec(text);
  if (!nm) throw new AsmError(`cannot parse "${text}"`, line);
  const name = nm[1].replace(/^\./, '').toUpperCase();
  const rest = nm[2].trim();
  const raw = rest ? splitOperands(rest, line) : [];
  const directive = DIRECTIVES.has(name) || nm[1].startsWith('.');
  const operands = directive ? [] : raw.map((r) => parseOperand(r, line));
  return { line, label, name, directive, operands, raw };
}

export const DIRECTIVES = new Set(['DB', 'DW', 'ORG', 'EQU']);

function splitOperands(rest, line) {
  const parts = [];
  let cur = '';
  let inStr = false;
  for (const c of rest) {
    if (c === '"') inStr = !inStr;
    if (c === ',' && !inStr) { parts.push(cur.trim()); cur = ''; } else cur += c;
  }
  if (inStr) throw new AsmError('unterminated string', line);
  parts.push(cur.trim());
  if (parts.some((p) => p === '')) throw new AsmError('empty operand', line);
  return parts;
}

/** Tokenize a whole source text; blank lines are dropped. */
export function tokenize(source) {
  return source.split(/\r?\n/).map((l, i) => tokenizeLine(l, i + 1)).filter((t) => t.label || t.name);
}
