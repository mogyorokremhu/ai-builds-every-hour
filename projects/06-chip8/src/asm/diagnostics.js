// Assembler diagnostics: collect every error, show source excerpts, suggest fixes.
import { assemble } from './assembler.js';
import { AsmError } from './tokenizer.js';
import { MNEMONICS } from './mnemonics.js';

/** Levenshtein edit distance between two strings. */
export function editDistance(a, b) {
  const prev = Array.from({ length: b.length + 1 }, (_, i) => i);
  for (let i = 1; i <= a.length; i++) {
    let diag = prev[0];
    prev[0] = i;
    for (let j = 1; j <= b.length; j++) {
      const tmp = prev[j];
      prev[j] = Math.min(prev[j] + 1, prev[j - 1] + 1, diag + (a[i - 1] === b[j - 1] ? 0 : 1));
      diag = tmp;
    }
  }
  return prev[b.length];
}

/** Closest candidate within `maxDist` edits (case-insensitive), or null. */
export function suggest(word, candidates, maxDist = 2) {
  let best = null;
  let bestD = maxDist + 1;
  for (const c of candidates) {
    const d = editDistance(word.toLowerCase(), String(c).toLowerCase());
    if (d < bestD) { best = c; bestD = d; }
  }
  return best;
}

/** First word of a line after an optional label: the mnemonic text. */
function mnemonicOf(text) {
  const m = /^\s*(?:[A-Za-z_]\w*:)?\s*([A-Za-z_]\w*)/.exec(text);
  return m ? m[1] : null;
}

/**
 * Assemble and collect ALL errors instead of stopping at the first.
 * Failing lines are blanked and assembly retried (at most `limit` times).
 * @returns {{ok:boolean, result:object|null, errors:{line:number,message:string,hint:string|null}[]}}
 */
export function diagnose(source, { origin, limit = 50 } = {}) {
  const lines = source.split(/\r?\n/);
  const errors = [];
  for (let n = 0; n <= limit; n++) {
    try {
      const result = assemble(lines.join('\n'), origin === undefined ? {} : { origin });
      return { ok: errors.length === 0, result: errors.length ? null : result, errors };
    } catch (e) {
      if (!(e instanceof AsmError)) throw e;
      const text = lines[e.line - 1] ?? '';
      const message = e.message.replace(/^line \d+: /, '');
      let hint = null;
      if (message.startsWith('no form of')) {
        const word = mnemonicOf(text);
        const guess = word && suggest(word, Object.keys(MNEMONICS));
        if (guess && guess.toLowerCase() !== word.toLowerCase()) hint = `did you mean "${guess.toUpperCase()}"?`;
      }
      errors.push({ line: e.line, message, hint });
      lines[e.line - 1] = '';
    }
  }
  return { ok: false, result: null, errors };
}

/** Render one error as `file:line: message` plus a source excerpt with a caret. */
export function formatDiagnostic(err, source, file = '<input>') {
  const text = source.split(/\r?\n/)[err.line - 1] ?? '';
  const gutter = String(err.line).padStart(4);
  const col = Math.max(0, text.search(/\S/));
  const out = [`${file}:${err.line}: error: ${err.message}`, `${gutter} | ${text}`,
    `${' '.repeat(4)} | ${' '.repeat(col)}${'^'.repeat(Math.max(1, text.trim().length))}`];
  if (err.hint) out.push(`     = ${err.hint}`);
  return out.join('\n');
}

/** Format every error plus a summary line. */
export function formatReport(errors, source, file) {
  const body = errors.map((e) => formatDiagnostic(e, source, file)).join('\n\n');
  return `${body}\n\n${errors.length} error${errors.length === 1 ? '' : 's'}`;
}
