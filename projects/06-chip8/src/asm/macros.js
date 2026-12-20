// Macro preprocessor: `macro NAME p1, p2 ... endm` with parameter substitution,
// per-expansion unique labels (`\@`), nested macro calls and recursion limits.
import { AsmError } from './tokenizer.js';

const MAX_DEPTH = 16;
const MAX_LINES = 20000;

function stripComment(src) {
  let inStr = false;
  for (let i = 0; i < src.length; i++) {
    if (src[i] === '"') inStr = !inStr;
    else if (src[i] === ';' && !inStr) return src.slice(0, i);
  }
  return src;
}

function splitArgs(text) {
  const out = [];
  let cur = '';
  let inStr = false;
  let depth = 0;
  for (const c of text) {
    if (c === '"') inStr = !inStr;
    if (!inStr && c === '(') depth++;
    if (!inStr && c === ')') depth--;
    if (c === ',' && !inStr && depth === 0) { out.push(cur.trim()); cur = ''; } else cur += c;
  }
  if (cur.trim() || out.length) out.push(cur.trim());
  return out;
}

/**
 * Expand macros in source text.
 * @returns {{source:string, lineMap:number[], macros:Map<string,{params:string[],body:string[],line:number}>}}
 *   lineMap[i] is the original 1-based line that expanded line i came from.
 */
export function expandMacros(source) {
  const input = source.split(/\r?\n/);
  const macros = new Map();
  const body = [];
  // Pass A: collect definitions, blank them out so line numbers stay aligned.
  const rest = [];
  for (let i = 0; i < input.length; i++) {
    const m = /^\s*macro\s+([A-Za-z_]\w*)\s*(.*)$/i.exec(stripComment(input[i]));
    if (!m) {
      if (/^\s*endm\b/i.test(stripComment(input[i]))) throw new AsmError('endm without macro', i + 1);
      rest.push({ text: input[i], line: i + 1 });
      continue;
    }
    const name = m[1].toUpperCase();
    if (macros.has(name)) throw new AsmError(`macro "${name}" already defined`, i + 1);
    const params = m[2].trim() ? splitArgs(m[2]) : [];
    for (const p of params) if (!/^[A-Za-z_]\w*$/.test(p)) throw new AsmError(`bad macro parameter "${p}"`, i + 1);
    if (new Set(params.map((p) => p.toLowerCase())).size !== params.length) throw new AsmError('duplicate macro parameter', i + 1);
    const lines = [];
    let j = i + 1;
    for (; j < input.length; j++) {
      const t = stripComment(input[j]);
      if (/^\s*endm\b/i.test(t)) break;
      if (/^\s*macro\b/i.test(t)) throw new AsmError('macro definitions cannot nest', j + 1);
      lines.push(input[j]);
    }
    if (j >= input.length) throw new AsmError(`macro "${name}" has no endm`, i + 1);
    macros.set(name, { params, body: lines, line: i + 1 });
    i = j;
  }
  if (macros.size === 0) {
    return { source, lineMap: input.map((_, i) => i + 1), macros };
  }
  // Pass B: expand invocations.
  let counter = 0;
  const outText = [];
  const lineMap = [];
  const emit = (text, line) => {
    if (outText.length >= MAX_LINES) throw new AsmError('macro expansion too large', line);
    outText.push(text);
    lineMap.push(line);
  };
  const expandLine = (text, line, depth, stack) => {
    const m = /^(\s*(?:[A-Za-z_.][\w.]*:\s*)?)([A-Za-z_]\w*)(?:\s+(.*))?$/.exec(stripComment(text));
    const def = m && macros.get(m[2].toUpperCase());
    if (!def) { emit(text, line); return; }
    const name = m[2].toUpperCase();
    if (depth >= MAX_DEPTH || stack.includes(name)) throw new AsmError(`macro "${name}" expands recursively`, line);
    const args = m[3] && m[3].trim() ? splitArgs(m[3]) : [];
    if (args.length !== def.params.length) {
      throw new AsmError(`macro ${name} takes ${def.params.length} argument(s), got ${args.length}`, line);
    }
    const id = ++counter;
    if (m[1].trim()) emit(m[1].trimEnd(), line); // keep a label that preceded the call
    for (const b of def.body) {
      let t = b.replace(/\\@/g, `_m${id}`);
      def.params.forEach((p, k) => {
        t = t.replace(new RegExp(`\\b${p}\\b`, 'gi'), () => args[k]);
      });
      expandLine(t, line, depth + 1, [...stack, name]);
    }
  };
  for (const r of rest) expandLine(r.text, r.line, 0, []);
  body.push(...outText);
  return { source: body.join('\n'), lineMap, macros };
}
