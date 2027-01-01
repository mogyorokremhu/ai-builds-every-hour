import test from 'node:test';
import assert from 'node:assert/strict';
import { pairKey, orderByBodyPair, orderGreedyChain, orderBottomUp, localityScore, orderContacts } from '../src/constraint_order.js';

const B = (uid, y = 0) => ({ uid, pos: { x: 0, y } });
const C = (a, b) => ({ bodyA: a, bodyB: b });
const bodies = Array.from({ length: 6 }, (_, i) => B(i + 1, i * 10));
const shuffled = [C(bodies[4], bodies[5]), C(bodies[0], bodies[1]), C(bodies[2], bodies[3]), C(bodies[1], bodies[2]), C(bodies[3], bodies[4])];

test('pairKey is canonical', () => {
  assert.deepEqual(pairKey(C(bodies[3], bodies[1])), [2, 4]);
});

test('orderByBodyPair sorts ascending and keeps all contacts', () => {
  const o = orderByBodyPair(shuffled);
  assert.equal(o.length, shuffled.length);
  assert.deepEqual(o.map((c) => pairKey(c)[0]), [1, 2, 3, 4, 5]);
});

test('greedy chain improves locality over shuffled order', () => {
  const chain = orderGreedyChain(shuffled);
  assert.equal(new Set(chain).size, shuffled.length);
  assert.ok(localityScore(chain).shared > localityScore(shuffled).shared);
  assert.equal(localityScore(chain).shared, 4);
});

test('bottomUp puts the lowest contact (largest y) first, stable on ties', () => {
  const o = orderBottomUp(shuffled);
  assert.equal(o[0], shuffled[0]);
  const tie = [C(B(1, 5), B(2, 5)), C(B(3, 5), B(4, 5))];
  assert.deepEqual(orderBottomUp(tie), tie);
});

test('orderContacts dispatches and rejects unknown strategies', () => {
  assert.deepEqual(orderContacts(shuffled, 'none'), shuffled);
  assert.notEqual(orderContacts(shuffled, 'none'), shuffled);
  assert.throws(() => orderContacts(shuffled, 'bogus'));
  assert.ok(localityScore(orderContacts(shuffled, 'pair')).jump < localityScore(shuffled).jump);
});
