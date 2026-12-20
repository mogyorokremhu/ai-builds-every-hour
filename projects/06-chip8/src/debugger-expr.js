// Expression language for conditional breakpoints and watches.
// Names: V0..VF, I, PC, SP, DT, ST. Memory: [addr] or mem[addr]. Numbers: 12, 0x1F, 0b101, $1F.
// Operators (low -> high): || && | ^ & == != < <= > >= << >> + - * / % and unary ! ~ -.

const PRECEDENCE = [
  ['||'], ['&&'], ['|'], ['^'], ['&'], ['==', '!='], ['<', '<=', '>', '>='], ['<<', '>>'], ['+', '-'], ['*', '/', '%'],
];
const OPS = new Map([
  ['||', (a, b) => (a || b ? 1 : 0)], ['&&', (a, b) => (a && b ? 1 : 0)],
  ['|', (a, b) => a | b], ['^', (a, b) => a ^ b], ['&', (a, b) => a & b],
  ['==', (a, b) => +(a === b)], ['!=', (a, b) => +(a !== b)],
  ['<', (a, b) => +(a < b)], ['<=', (a, b) => +(a <= b)], ['>', (a, b) => +(a > b)], ['>=', (a, b) => +(a >= b)],
  ['<<', (a, b) => a << b], ['>>', (a, b) => a >> b],
  ['+', (a, b) => a + b], ['-', (a, b) => a - b], ['*', (a, b) => a * b],
  ['/', (a, b) => (b === 0 ? 0 : Math.trunc(a / b))], ['%', (a, b) => (b === 0 ? 0 : a % b)],
]);

export class ExprError extends Error {}

/** Split text into tokens: { t: 'num'|'name'|'op', v }. */
export function tokenize(text) {
  const out = [];
  const re = /\s*(?:(0x[0-9a-f]+|0b[01]+|\$[0-9a-f]+|\d+)|([A-Za-z_]\w*)|(\|\||&&|<<|>>|==|!=|<=|>=|[-+*/%&|^~!<>()[\]]))/iy;
  let pos = 0;
  while (pos < text.length) {
    if (/^\s*$/.test(text.slice(pos))) break;
    re.lastIndex = pos;
    const m = re.exec(text);
    if (!m) throw new ExprError(`unexpected character '${text.slice(pos).trim()[0]}'`);
    pos = re.lastIndex;
    if (m[1] !== undefined) {
      const s = m[1].toLowerCase();
      const v = s[0] === '$' ? parseInt(s.slice(1), 16) : s.startsWith('0b') ? parseInt(s.slice(2), 2) : Number(s);
      out.push({ t: 'num', v });
    } else if (m[2] !== undefined) out.push({ t: 'name', v: m[2].toUpperCase() });
    else out.push({ t: 'op', v: m[3] });
  }
  return out;
}

function readName(name, machine) {
  const cpu = machine.cpu;
  if (/^V[0-9A-F]$/.test(name)) return cpu.V[parseInt(name[1], 16)];
  switch (name) {
    case 'I': return cpu.I;
    case 'PC': return cpu.pc;
    case 'SP': return cpu.sp;
    case 'DT': return machine.timers.delay;
    case 'ST': return machine.timers.sound;
    default: throw new ExprError(`unknown name '${name}'`);
  }
}

/** Parse to an AST. */
export function parse(text) {
  const toks = tokenize(text);
  let i = 0;
  const peek = () => toks[i];
  const isOp = (v) => toks[i] && toks[i].t === 'op' && toks[i].v === v;
  const expect = (v) => { if (!isOp(v)) throw new ExprError(`expected '${v}'`); i++; };

  function binary(level) {
    if (level >= PRECEDENCE.length) return unary();
    let left = binary(level + 1);
    while (peek() && peek().t === 'op' && PRECEDENCE[level].includes(peek().v)) {
      const op = toks[i++].v;
      left = { k: 'bin', op, l: left, r: binary(level + 1) };
    }
    return left;
  }
  function unary() {
    const t = peek();
    if (t && t.t === 'op' && (t.v === '!' || t.v === '~' || t.v === '-')) {
      i++;
      return { k: 'un', op: t.v, e: unary() };
    }
    return primary();
  }
  function primary() {
    const t = toks[i++];
    if (!t) throw new ExprError('unexpected end of expression');
    if (t.t === 'num') return { k: 'num', v: t.v };
    if (t.t === 'name') {
      if (t.v === 'MEM' || t.v === 'M') { expect('['); const e = binary(0); expect(']'); return { k: 'mem', e }; }
      return { k: 'name', v: t.v };
    }
    if (t.v === '(') { const e = binary(0); expect(')'); return e; }
    if (t.v === '[') { const e = binary(0); expect(']'); return { k: 'mem', e }; }
    throw new ExprError(`unexpected '${t.v}'`);
  }

  if (!toks.length) throw new ExprError('empty expression');
  const ast = binary(0);
  if (i < toks.length) throw new ExprError(`unexpected '${toks[i].v}'`);
  return ast;
}

function run(node, machine) {
  switch (node.k) {
    case 'num': return node.v;
    case 'name': return readName(node.v, machine);
    case 'mem': return machine.memory.read(run(node.e, machine) & 0xfff);
    case 'un': {
      const v = run(node.e, machine);
      return node.op === '!' ? +!v : node.op === '~' ? ~v & 0xffff : -v;
    }
    default: return OPS.get(node.op)(run(node.l, machine), run(node.r, machine));
  }
}

/** Evaluate an AST (or expression text) against a machine. */
export function evaluateExpr(exprOrText, machine) {
  return run(typeof exprOrText === 'string' ? parse(exprOrText) : exprOrText, machine);
}

/** Compile text once into a `(machine) => boolean` condition; throws ExprError on bad syntax or names. */
export function compileCondition(text) {
  const ast = parse(text);
  (function check(n) {
    if (n.k === 'name') readName(n.v, { cpu: { V: new Uint8Array(16) }, timers: {} });
    for (const c of [n.l, n.r, n.e]) if (c) check(c);
  })(ast);
  const fn = (machine) => run(ast, machine) !== 0;
  fn.source = text;
  return fn;
}
