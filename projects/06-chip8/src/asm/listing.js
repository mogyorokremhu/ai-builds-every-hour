// Listing and symbol-table output for the assembler.
import { assemble } from './assembler.js';

const hex = (n, w = 4) => n.toString(16).padStart(w, '0');
const EQU_RE = /^\s*(?:([A-Za-z_.][\w.]*)\s*:?\s+equ\b|([A-Za-z_.][\w.]*)\s*:\s*equ\b|equ\s+([A-Za-z_.][\w.]*))/i;

/** Names defined by `equ` in the source (constants, as opposed to address labels). */
export function constantNames(source) {
  const out = new Set();
  for (const raw of source.split(/\r?\n/)) {
    const m = EQU_RE.exec(raw.replace(/;.*$/, ''));
    if (m) out.add(m[1] || m[2] || m[3]);
  }
  return out;
}

/**
 * Symbol table rows: {name, value, kind:'label'|'const'}.
 * @param {{symbols:Map<string,number>}} result  assemble() result
 * @param {string} source  original source (used to tell labels from equ constants)
 * @param {'name'|'value'} sortBy
 */
export function symbolTable(result, source = '', sortBy = 'name') {
  const consts = constantNames(source);
  const rows = [...result.symbols].map(([name, value]) => ({ name, value, kind: consts.has(name) ? 'const' : 'label' }));
  rows.sort(sortBy === 'value' ? (a, b) => a.value - b.value || a.name.localeCompare(b.name) : (a, b) => a.name.localeCompare(b.name));
  return rows;
}

/** Render the symbol table as aligned text. */
export function formatSymbols(result, source = '', { sortBy = 'name' } = {}) {
  const rows = symbolTable(result, source, sortBy);
  if (!rows.length) return '(no symbols)';
  const w = Math.max(6, ...rows.map((r) => r.name.length));
  return ['SYMBOL'.padEnd(w) + '  VALUE  KIND', ...rows.map((r) => `${r.name.padEnd(w)}  ${hex(r.value).padStart(5, ' ')}  ${r.kind}`)].join('\n');
}

/**
 * Full listing: line number, address, up to `perRow` bytes, original source line.
 * Long data runs continue on extra rows with an empty source column.
 */
export function formatFullListing(result, source, { perRow = 4 } = {}) {
  const srcLines = source.split(/\r?\n/);
  const byLine = new Map();
  for (const e of result.listing) if (!byLine.has(e.line)) byLine.set(e.line, []);
  for (const e of result.listing) byLine.get(e.line).push(e);
  const out = [];
  const seen = new Set();
  const emit = (ln, addr, bytes, text) => {
    out.push(`${String(ln).padStart(4)}  ${addr === null ? '    ' : hex(addr)}  ${bytes.padEnd(perRow * 2)}  ${text}`.trimEnd());
  };
  srcLines.forEach((text, i) => {
    const ln = i + 1;
    const entries = byLine.get(ln);
    if (!entries || seen.has(ln)) return emit(ln, null, '', text);
    seen.add(ln);
    entries.forEach((e, k) => {
      for (let o = 0; o < Math.max(1, e.bytes.length); o += perRow) {
        const chunk = e.bytes.slice(o, o + perRow).map((b) => hex(b, 2)).join('');
        emit(o === 0 && k === 0 ? ln : '', o === 0 ? e.addr : e.addr + o, chunk, o === 0 && k === 0 ? text : '');
      }
    });
  });
  return out.join('\n');
}

/** Memory map: contiguous used ranges with sizes, plus total. */
export function memoryMap(result) {
  const spans = [];
  for (const e of result.listing) {
    if (!e.bytes.length) continue;
    const last = spans[spans.length - 1];
    if (last && last.end === e.addr) last.end += e.bytes.length;
    else spans.push({ start: e.addr, end: e.addr + e.bytes.length });
  }
  return spans.map((s) => ({ ...s, size: s.end - s.start }));
}

/** One-call helper: assemble and render listing + symbols + map. */
export function assembleWithReport(source, opts = {}) {
  const result = assemble(source, opts);
  const map = memoryMap(result);
  const text = [
    formatFullListing(result, source, opts),
    '',
    formatSymbols(result, source, opts),
    '',
    'MEMORY MAP',
    ...map.map((s) => `  ${hex(s.start)}-${hex(s.end - 1)}  ${s.size} bytes`),
    `  total ${result.bytes.length} bytes`,
  ].join('\n');
  return { result, text };
}
