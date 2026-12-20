// Conditional assembly: `if expr` / `ifdef SYM` / `ifndef SYM` / `elif expr` / `else` / `endif`,
// plus `define NAME [expr]` / `undef NAME`. Inactive lines are blanked so line numbers stay aligned.
import { AsmError } from './tokenizer.js';
import { evaluate } from './expr.js';

const MAX_NEST = 32;

function stripComment(src) {
  let inStr = false;
  for (let i = 0; i < src.length; i++) {
    if (src[i] === '"') inStr = !inStr;
    else if (src[i] === ';' && !inStr) return src.slice(0, i);
  }
  return src;
}

const CMP = [['==', (a, b) => a === b], ['!=', (a, b) => a !== b], ['<=', (a, b) => a <= b],
  ['>=', (a, b) => a >= b], ['<', (a, b) => a < b], ['>', (a, b) => a > b]];

/** Evaluate a condition: an expression, optionally with one comparison (== != < > <= >=). `&&`/`||` join parts. */
export function evalCondition(text, symbols, line) {
  const t = text.trim();
  if (!t) throw new AsmError('missing condition', line);
  for (const [op, join] of [['||', (a, b) => a || b], ['&&', (a, b) => a && b]]) {
    const idx = t.indexOf(op);
    if (idx > 0) {
      return join(evalCondition(t.slice(0, idx), symbols, line), evalCondition(t.slice(idx + 2), symbols, line));
    }
  }
  if (t.startsWith('!') && t[1] !== '=') return !evalCondition(t.slice(1), symbols, line);
  for (const [op, fn] of CMP) {
    const idx = t.indexOf(op);
    if (idx > 0) {
      return fn(evaluate(t.slice(0, idx), symbols, line), evaluate(t.slice(idx + op.length), symbols, line));
    }
  }
  return evaluate(t, symbols, line) !== 0;
}

/**
 * Resolve conditional directives.
 * @param {string} source
 * @param {Record<string,number>} [predefined] constants available to conditions (like -D on the command line)
 * @returns {{source:string, defines:Map<string,number>}}
 */
export function resolveConditionals(source, predefined = {}) {
  const defines = new Map(Object.entries(predefined));
  const input = source.split(/\r?\n/);
  const out = [];
  // Each frame: {parentActive, taken (some branch already true), active, seenElse, line}
  const stack = [];
  const active = () => (stack.length ? stack[stack.length - 1].active : true);

  for (let i = 0; i < input.length; i++) {
    const line = i + 1;
    const code = stripComment(input[i]);
    const m = /^\s*(ifdef|ifndef|if|elif|else|endif|define|undef)\b\s*(.*)$/i.exec(code);
    if (m) {
      const kw = m[1].toLowerCase();
      const arg = m[2].trim();
      if (kw === 'if' || kw === 'ifdef' || kw === 'ifndef') {
        if (stack.length >= MAX_NEST) throw new AsmError('conditionals nested too deeply', line);
        const parent = active();
        let cond = false;
        if (parent) {
          if (kw === 'if') cond = evalCondition(arg, defines, line);
          else {
            if (!/^[A-Za-z_.][\w.]*$/.test(arg)) throw new AsmError(`${kw} needs a symbol name`, line);
            cond = defines.has(arg) === (kw === 'ifdef');
          }
        }
        stack.push({ parent, taken: cond, active: parent && cond, seenElse: false, line });
      } else if (kw === 'elif' || kw === 'else') {
        const f = stack[stack.length - 1];
        if (!f) throw new AsmError(`${kw} without if`, line);
        if (f.seenElse) throw new AsmError(`${kw} after else`, line);
        if (kw === 'else') {
          f.seenElse = true;
          f.active = f.parent && !f.taken;
          f.taken = true;
        } else if (f.parent && !f.taken) {
          f.active = evalCondition(arg, defines, line);
          f.taken = f.active;
        } else f.active = false;
      } else if (kw === 'endif') {
        if (!stack.length) throw new AsmError('endif without if', line);
        stack.pop();
      } else if (active()) {
        const d = /^([A-Za-z_.][\w.]*)\s*(.*)$/.exec(arg);
        if (!d) throw new AsmError(`${kw} needs a symbol name`, line);
        if (kw === 'undef') defines.delete(d[1]);
        else defines.set(d[1], d[2] ? evaluate(d[2], defines, line) : 1);
      }
      out.push('');
      continue;
    }
    if (!active()) {
      out.push('');
      continue;
    }
    const e = /^\s*([A-Za-z_.][\w.]*)\s+equ\s+(.+)$/i.exec(code);
    if (e) {
      try { defines.set(e[1], evaluate(e[2], defines, line)); } catch { /* label-dependent: not usable in conditions */ }
    }
    out.push(input[i]);
  }
  if (stack.length) throw new AsmError('if without endif', stack[stack.length - 1].line);
  return { source: out.join('\n'), defines };
}
