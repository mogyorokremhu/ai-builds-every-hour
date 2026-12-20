// Mnemonic table: each mnemonic has forms (operand-kind patterns) and an encoder.
// Pattern atoms: 'reg', 'val' (num or ident, resolved later), 'indirect',
// or a literal special like 'I', 'DT', 'ST', 'K', 'F', 'HF', 'B', 'R'.
// encode(args) gets the numeric values of the operands in order.
const form = (pattern, encode) => ({ pattern, encode });
const x = (r) => r << 8;
const y = (r) => r << 4;

export const MNEMONICS = {
  CLS: [form([], () => 0x00e0)],
  RET: [form([], () => 0x00ee)],
  LOW: [form([], () => 0x00fe)],
  HIGH: [form([], () => 0x00ff)],
  EXIT: [form([], () => 0x00fd)],
  SCR: [form([], () => 0x00fb)],
  SCL: [form([], () => 0x00fc)],
  PLANE: [form(['val'], ([n]) => 0xf001 | ((n & 0xf) << 8))],
  SCD: [form(['val'], ([n]) => 0x00c0 | (n & 0xf))],
  SYS: [form(['val'], ([a]) => a & 0xfff)],
  JP: [
    form(['val'], ([a]) => 0x1000 | a),
    form(['reg', 'val'], ([r, a]) => (r === 0 ? 0xb000 | a : null)),
  ],
  CALL: [form(['val'], ([a]) => 0x2000 | a)],
  SE: [
    form(['reg', 'reg'], ([a, b]) => 0x5000 | x(a) | y(b)),
    form(['reg', 'val'], ([a, k]) => 0x3000 | x(a) | k),
  ],
  SNE: [
    form(['reg', 'reg'], ([a, b]) => 0x9000 | x(a) | y(b)),
    form(['reg', 'val'], ([a, k]) => 0x4000 | x(a) | k),
  ],
  AUDIO: [form([], () => 0xf002)],
  PITCH: [form(['reg'], ([r]) => 0xf03a | x(r))],
  LDL: [form(['I', 'val'], () => 0xf000)],
  LD: [
    form(['I', 'val'], ([, a]) => 0xa000 | a),
    form(['reg', 'DT'], ([r]) => 0xf007 | x(r)),
    form(['reg', 'K'], ([r]) => 0xf00a | x(r)),
    form(['DT', 'reg'], ([, r]) => 0xf015 | x(r)),
    form(['ST', 'reg'], ([, r]) => 0xf018 | x(r)),
    form(['F', 'reg'], ([, r]) => 0xf029 | x(r)),
    form(['HF', 'reg'], ([, r]) => 0xf030 | x(r)),
    form(['B', 'reg'], ([, r]) => 0xf033 | x(r)),
    form(['indirect', 'reg'], ([, r]) => 0xf055 | x(r)),
    form(['reg', 'indirect'], ([r]) => 0xf065 | x(r)),
    form(['R', 'reg'], ([, r]) => 0xf075 | x(r)),
    form(['reg', 'R'], ([r]) => 0xf085 | x(r)),
    form(['reg', 'reg'], ([a, b]) => 0x8000 | x(a) | y(b)),
    form(['reg', 'val'], ([r, k]) => 0x6000 | x(r) | k),
  ],
  ADD: [
    form(['I', 'reg'], ([, r]) => 0xf01e | x(r)),
    form(['reg', 'reg'], ([a, b]) => 0x8004 | x(a) | y(b)),
    form(['reg', 'val'], ([r, k]) => 0x7000 | x(r) | k),
  ],
  OR: [form(['reg', 'reg'], ([a, b]) => 0x8001 | x(a) | y(b))],
  AND: [form(['reg', 'reg'], ([a, b]) => 0x8002 | x(a) | y(b))],
  XOR: [form(['reg', 'reg'], ([a, b]) => 0x8003 | x(a) | y(b))],
  SUB: [form(['reg', 'reg'], ([a, b]) => 0x8005 | x(a) | y(b))],
  SHR: [form(['reg'], ([a]) => 0x8006 | x(a) | y(a)), form(['reg', 'reg'], ([a, b]) => 0x8006 | x(a) | y(b))],
  SUBN: [form(['reg', 'reg'], ([a, b]) => 0x8007 | x(a) | y(b))],
  SHL: [form(['reg'], ([a]) => 0x800e | x(a) | y(a)), form(['reg', 'reg'], ([a, b]) => 0x800e | x(a) | y(b))],
  RND: [form(['reg', 'val'], ([r, k]) => 0xc000 | x(r) | k)],
  DRW: [form(['reg', 'reg', 'val'], ([a, b, n]) => 0xd000 | x(a) | y(b) | n)],
  SAVE: [form(['reg', 'reg'], ([a, b]) => 0x5002 | x(a) | y(b))],
  LOAD: [form(['reg', 'reg'], ([a, b]) => 0x5003 | x(a) | y(b))],
  SKP: [form(['reg'], ([a]) => 0xe09e | x(a))],
  SKNP: [form(['reg'], ([a]) => 0xe0a1 | x(a))],
};

/** Does an operand (from tokenizeLine) match a pattern atom? */
export function matchAtom(atom, op) {
  if (atom === 'reg') return op.kind === 'reg';
  if (atom === 'val') return op.kind === 'num' || op.kind === 'ident' || op.kind === 'expr';
  if (atom === 'indirect') return op.kind === 'indirect';
  return op.kind === 'special' && op.value === atom;
}

/** Find the first form of a mnemonic whose pattern matches the operands, or null. */
export function findForm(name, operands) {
  const forms = MNEMONICS[name];
  if (!forms) return null;
  return forms.find((f) => f.pattern.length === operands.length && f.pattern.every((a, i) => matchAtom(a, operands[i]))) ?? null;
}

/** Number of bytes every instruction occupies (CHIP-8 is fixed width). */
export const INSTRUCTION_SIZE = 2;
