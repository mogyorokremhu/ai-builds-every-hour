import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { seededRng } from '../src/ops/random.js';

const run = (words, opts) => {
  const m = new Machine(opts);
  m.loadRom(words.flatMap((w) => [w >> 8, w & 0xff]));
  for (let i = 0; i < words.length; i++) m.step();
  return m;
};
const V = (m, i) => m.cpu.getV(i);

test('8xy0-8xy3 logic ops', () => {
  assert.equal(V(run([0x61f0, 0x620f, 0x8120]), 1), 0x0f);
  assert.equal(V(run([0x61f0, 0x620f, 0x8121]), 1), 0xff);
  assert.equal(V(run([0x61fc, 0x620f, 0x8122]), 1), 0x0c);
  assert.equal(V(run([0x61ff, 0x620f, 0x8123]), 1), 0xf0);
});

test('8xy4 sets carry', () => {
  let m = run([0x61fe, 0x6203, 0x8124]);
  assert.equal(V(m, 1), 1); assert.equal(V(m, 0xf), 1);
  m = run([0x6101, 0x6202, 0x8124]);
  assert.equal(V(m, 1), 3); assert.equal(V(m, 0xf), 0);
});

test('8xy5 / 8xy7 borrow flags', () => {
  let m = run([0x6105, 0x6203, 0x8125]);
  assert.equal(V(m, 1), 2); assert.equal(V(m, 0xf), 1);
  m = run([0x6103, 0x6205, 0x8125]);
  assert.equal(V(m, 1), 0xfe); assert.equal(V(m, 0xf), 0);
  m = run([0x6103, 0x6205, 0x8127]);
  assert.equal(V(m, 1), 2); assert.equal(V(m, 0xf), 1);
  m = run([0x6105, 0x6203, 0x8127]);
  assert.equal(V(m, 0xf), 0);
});

test('shifts put the shifted-out bit in VF', () => {
  let m = run([0x6203, 0x8126]);
  assert.equal(V(m, 1), 1); assert.equal(V(m, 0xf), 1);
  m = run([0x62c1, 0x812e]);
  assert.equal(V(m, 1), 0x82); assert.equal(V(m, 0xf), 1);
});

test('flag wins when Vx is VF', () => {
  const m = run([0x6fff, 0x6001, 0x8f04]);
  assert.equal(V(m, 0xf), 1);
});

test('Cxkk uses the injected rng and masks with kk', () => {
  const m = run([0xc1ff, 0xc20f], { rng: () => 0xab });
  assert.equal(V(m, 1), 0xab); assert.equal(V(m, 2), 0x0b);
});

test('seededRng is deterministic and byte-sized', () => {
  const a = seededRng(7), b = seededRng(7);
  for (let i = 0; i < 50; i++) { const x = a(); assert.equal(x, b()); assert.ok(x >= 0 && x < 256); }
});
