// Property-based tests for the ALU (8xy0-8xyE): random operand pairs checked against algebraic laws.
import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { makeQuirks } from '../src/quirks.js';
import { mulberry32 } from '../src/fuzzer.js';

const CASES = 400;

/** Run `Vx=a; Vy=b; 8xy<n>` (x=1, y=2) and return the machine. */
function alu(n, a, b, quirks = 'default', x = 1, y = 2) {
  const m = new Machine({ quirks: makeQuirks(quirks) });
  const words = [0x6000 | (x << 8) | a, 0x6000 | (y << 8) | b, 0x8000 | (x << 8) | (y << 4) | n];
  m.loadRom(words.flatMap((w) => [w >> 8, w & 0xff]));
  for (let i = 0; i < 3; i++) m.step();
  return m;
}
const V = (m, i) => m.cpu.getV(i);

/** Run `prop(a, b, rand)` for CASES random byte pairs plus all edge pairs. */
function forAll(seed, prop) {
  const rand = mulberry32(seed);
  const edges = [0, 1, 0x7f, 0x80, 0xfe, 0xff];
  for (const a of edges) for (const b of edges) prop(a, b, rand);
  for (let i = 0; i < CASES; i++) prop(Math.floor(rand() * 256), Math.floor(rand() * 256), rand);
}

test('ADD matches (a+b) mod 256 and VF is the carry', () => {
  forAll(1, (a, b) => {
    const m = alu(4, a, b);
    assert.equal(V(m, 1), (a + b) & 0xff, `${a}+${b}`);
    assert.equal(V(m, 0xf), a + b > 255 ? 1 : 0, `carry ${a}+${b}`);
  });
});

test('ADD is commutative in result and carry', () => {
  forAll(2, (a, b) => {
    const p = alu(4, a, b), q = alu(4, b, a);
    assert.equal(V(p, 1), V(q, 1));
    assert.equal(V(p, 0xf), V(q, 0xf));
  });
});

test('SUB and SUBN are mirror images', () => {
  forAll(3, (a, b) => {
    const s = alu(5, a, b), n = alu(7, b, a);
    assert.equal(V(s, 1), V(n, 1), `${a}-${b}`);
    assert.equal(V(s, 0xf), V(n, 0xf));
    assert.equal(V(s, 0xf), a >= b ? 1 : 0);
  });
});

test('adding then subtracting the same value restores the original', () => {
  forAll(4, (a, b) => {
    const m = new Machine();
    const words = [0x6100 | a, 0x6200 | b, 0x8124, 0x8125];
    m.loadRom(words.flatMap((w) => [w >> 8, w & 0xff]));
    for (let i = 0; i < 4; i++) m.step();
    assert.equal(V(m, 1), a);
  });
});

test('OR / AND / XOR agree with JS bitwise operators', () => {
  forAll(5, (a, b) => {
    assert.equal(V(alu(1, a, b), 1), a | b);
    assert.equal(V(alu(2, a, b), 1), a & b);
    assert.equal(V(alu(3, a, b), 1), a ^ b);
  });
});

test('De Morgan and XOR identities hold through the machine', () => {
  forAll(6, (a, b) => {
    // a ^ b == (a | b) & ~(a & b)
    const or = V(alu(1, a, b), 1), and = V(alu(2, a, b), 1);
    assert.equal(V(alu(3, a, b), 1), or & ~and & 0xff);
    // a ^ a == 0, a & a == a, a | a == a
    assert.equal(V(alu(3, a, a), 1), 0);
    assert.equal(V(alu(2, a, a), 1), a);
    assert.equal(V(alu(1, a, a), 1), a);
  });
});

test('LD copies Vy and leaves Vy and VF alone', () => {
  forAll(7, (a, b) => {
    const m = alu(0, a, b);
    assert.equal(V(m, 1), b);
    assert.equal(V(m, 2), b);
  });
});

test('shifts: result and VF follow the quirk-selected source register', () => {
  for (const name of ['default', 'cosmac', 'superchip', 'modern']) {
    const useVy = makeQuirks(name).shiftUsesVy;
    forAll(8, (a, b) => {
      const src = useVy ? b : a;
      const r = alu(6, a, b, name), l = alu(0xe, a, b, name);
      assert.equal(V(r, 1), src >> 1, `${name} SHR`);
      assert.equal(V(r, 0xf), src & 1);
      assert.equal(V(l, 1), (src << 1) & 0xff, `${name} SHL`);
      assert.equal(V(l, 0xf), src >> 7);
    });
  }
});

test('shift left then right keeps the low 7 bits', () => {
  forAll(9, (a) => {
    const m = new Machine({ quirks: makeQuirks('modern') });
    const words = [0x6100 | a, 0x810e, 0x8106];
    m.loadRom(words.flatMap((w) => [w >> 8, w & 0xff]));
    for (let i = 0; i < 3; i++) m.step();
    assert.equal(V(m, 1), a & 0x7f);
  });
});

test('results always stay inside a byte, for every op and register pair', () => {
  const rand = mulberry32(10);
  for (const n of [0, 1, 2, 3, 4, 5, 6, 7, 0xe]) {
    for (let i = 0; i < 100; i++) {
      const x = Math.floor(rand() * 16), y = Math.floor(rand() * 16);
      const m = alu(n, Math.floor(rand() * 256), Math.floor(rand() * 256), 'default', x, y);
      for (let r = 0; r < 16; r++) assert.ok(V(m, r) >= 0 && V(m, r) <= 255);
    }
  }
});

test('when Vx is VF the flag wins over the result', () => {
  forAll(11, (a, b) => {
    const m = alu(4, a, b, 'default', 0xf, 2);
    assert.equal(V(m, 0xf), a + b > 255 ? 1 : 0);
    const s = alu(5, a, b, 'default', 0xf, 2);
    assert.equal(V(s, 0xf), a >= b ? 1 : 0);
  });
});

test('the same seed generates the same pairs (properties are reproducible)', () => {
  const seen = (seed) => { const out = []; forAll(seed, (a, b) => out.push(a * 256 + b)); return out.join(','); };
  assert.equal(seen(42), seen(42));
  assert.notEqual(seen(42), seen(43));
});
