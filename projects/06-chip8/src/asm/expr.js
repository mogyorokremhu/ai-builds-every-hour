// Assembler expression evaluator: C-like precedence, parentheses, unary operators, symbols, `$`, char literals.
import { AsmError } from './tokenizer.js';

// Binary operator precedence, loosest first.
const LEVELS = [['|'], ['^'], ['&'], ['<<', '>>'], ['+', '-'], ['*', '/', '%']];

const APPLY = {
  '|': (a, b) => a | b,
  '^': (a, b) => a ^ b,
  '&': (a, b) => a & b,
  '<<': (a, b) => a << b,
  '>>': (a, b) => a >> b,
  '+': (a, b) => a + b,
  '-': (a, b) => a - b,
  '*': (a, b) => a * b,
};

/**
 * Evaluate an expression string.
 * Supports: numbers (123, 0x1F, $1F, 0b101, %101), 'c' char literals, symbols, `$` (current address),
 * unary + - ~, binary * / % + - << >> & ^ |, and parentheses. Division truncates toward zero.
 * @param {string} text
 * @param {Map<string,number>|{has:Function,get:Function}} symbols
 * @param {number} line source line for error messages
 * @param {number} here value of `$`
 */
export function evaluate(text, symbols, line = 1, here = 0) {
  const src = String(text);
  let pos = 0;

  const fail = (msg) => { throw new AsmError(msg, line); };
  const skip = () => { while (pos < src.length && /\s/.test(src[pos])) pos++; };
  const peekOp = (ops) => {
    skip();
    // Longest operators first so `<<` is never read as two `<`.
    for (const op of [...ops].sort((a, b) => b.length - a.length)) {
      if (src.startsWith(op, pos)) return op;
    }
    return null;
  };

  function parseLevel(level) {
    if (level === LEVELS.length) return parseUnary();
    let left = parseLevel(level + 1);
    for (;;) {
      const op = peekOp(LEVELS[level]);
      if (!op) return left;
      pos += op.length;
      const right = parseLevel(level + 1);
      if (op === '/' || op === '%') {
        if (right === 0) fail(`division by zero in "${src.trim()}"`);
        left = op === '/' ? Math.trunc(left / right) : left % right;
      } else if ((op === '<<' || op === '>>') && (right < 0 || right > 31)) {
        fail(`shift count ${right} out of range in "${src.trim()}"`);
      } else {
        left = APPLY[op](left, right);
      }
    }
  }

  function parseUnary() {
    skip();
    const c = src[pos];
    if (c === '-') { pos++; return -parseUnary(); }
    if (c === '+') { pos++; return parseUnary(); }
    if (c === '~') { pos++; return ~parseUnary(); }
    return parsePrimary();
  }

  function parsePrimary() {
    skip();
    if (pos >= src.length) fail(`incomplete expression "${src.trim()}"`);
    if (src[pos] === '(') {
      pos++;
      const v = parseLevel(0);
      skip();
      if (src[pos] !== ')') fail(`missing ")" in "${src.trim()}"`);
      pos++;
      return v;
    }
    const rest = src.slice(pos);
    let m;
    if ((m = /^'(.)'/.exec(rest))) { pos += m[0].length; return m[1].charCodeAt(0); }
    if ((m = /^(?:0x|\$)([0-9a-f]+)/i.exec(rest))) { pos += m[0].length; return parseInt(m[1], 16); }
    if ((m = /^(?:0b|%)([01]+)/i.exec(rest))) { pos += m[0].length; return parseInt(m[1], 2); }
    if ((m = /^\d+/.exec(rest))) { pos += m[0].length; return parseInt(m[0], 10); }
    if (src[pos] === '$') { pos++; return here; }
    if ((m = /^[A-Za-z_.][\w.]*/.exec(rest))) {
      pos += m[0].length;
      if (!symbols.has(m[0])) fail(`undefined symbol "${m[0]}"`);
      return symbols.get(m[0]);
    }
    return fail(`unexpected "${src[pos]}" in "${src.trim()}"`);
  }

  skip();
  if (pos >= src.length) fail('empty expression');
  const value = parseLevel(0);
  skip();
  if (pos < src.length) fail(`bad expression "${src.trim()}" (unexpected "${src.slice(pos)}")`);
  return value;
}

/** True when text contains expression syntax beyond a lone number or symbol. */
export function looksLikeExpression(text) {
  return /[()*\/%+\-<>&|^~]|'.'/.test(text.trim().replace(/^(?:0b|%)[01]+$/i, '0'));
}
