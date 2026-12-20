// Include files and simple modules.
//   include "name.asm"        splice another source file in place (resolved via a files map or callback)
//   module NAME ... endmodule labels starting with `_` become private: `_loop` -> `NAME__loop`
import { AsmError } from './tokenizer.js';

const MAX_DEPTH = 16;

function stripComment(src) {
  let inStr = false;
  for (let i = 0; i < src.length; i++) {
    if (src[i] === '"') inStr = !inStr;
    else if (src[i] === ';' && !inStr) return src.slice(0, i);
  }
  return src;
}

/** Rename `_private` identifiers on one line, leaving string literals alone. */
function renamePrivate(text, mod) {
  return text.split(/("[^"]*")/).map((part) => (part.startsWith('"') ? part
    : part.replace(/(^|[^A-Za-z0-9_.$])(_[A-Za-z0-9_]*)/g, (_, pre, id) => `${pre}${mod}_${id}`))).join('');
}

/** Apply `module`/`endmodule` blocks to already-flat source. Line count is preserved. */
export function applyModules(source) {
  let mod = null;
  let modLine = 0;
  const out = source.split(/\r?\n/).map((raw, i) => {
    const code = stripComment(raw);
    const m = /^\s*(module|endmodule)\b\s*(\S*)\s*$/i.exec(code);
    if (m) {
      if (m[1].toLowerCase() === 'module') {
        if (mod) throw new AsmError(`module "${m[2]}" nested inside "${mod}"`, i + 1);
        if (!/^[A-Za-z][A-Za-z0-9]*$/.test(m[2])) throw new AsmError('module needs a plain name', i + 1);
        mod = m[2];
        modLine = i + 1;
      } else {
        if (!mod) throw new AsmError('endmodule without module', i + 1);
        mod = null;
      }
      return '';
    }
    return mod ? renamePrivate(raw, mod) : raw;
  });
  if (mod) throw new AsmError(`module "${mod}" is never closed`, modLine);
  return out.join('\n');
}

/**
 * Splice `include "file"` lines recursively.
 * @param {string} source
 * @param {Record<string,string>|((name:string)=>string|undefined)} files
 * @returns {{source:string, included:string[]}} flattened text and files pulled in (in order)
 */
export function resolveIncludes(source, files = {}) {
  const read = typeof files === 'function' ? files : (n) => files[n];
  const included = [];
  const walk = (text, stack) => {
    if (stack.length > MAX_DEPTH) throw new AsmError('includes nested too deeply', 0);
    return text.split(/\r?\n/).map((raw, i) => {
      const m = /^\s*include\s+"([^"]+)"\s*$/i.exec(stripComment(raw));
      if (!m) return raw;
      const name = m[1];
      if (stack.includes(name)) throw new AsmError(`circular include of "${name}" (${[...stack, name].join(' -> ')})`, i + 1);
      const body = read(name);
      if (typeof body !== 'string') throw new AsmError(`cannot include "${name}": file not found`, i + 1);
      if (!included.includes(name)) included.push(name);
      return walk(body, [...stack, name]);
    }).join('\n');
  };
  return { source: walk(source, []), included };
}

/** Includes then modules: the full "link" preprocessing step. */
export function linkSource(source, files = {}) {
  const r = resolveIncludes(source, files);
  return { source: applyModules(r.source), included: r.included };
}
