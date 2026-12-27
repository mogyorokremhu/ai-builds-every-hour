import test from 'node:test';
import assert from 'node:assert/strict';
import { packId, unpackId, flipId, collideWithIds, matchContacts, FEATURE } from '../src/contact_id.js';

const sq = (cx, cy, h = 1) => [
  { x: cx - h, y: cy - h }, { x: cx + h, y: cy - h }, { x: cx + h, y: cy + h }, { x: cx - h, y: cy + h },
];

test('pack/unpack round trip', () => {
  const u = unpackId(packId(3, 1, FEATURE.FACE, 2));
  assert.deepEqual(u, { refEdge: 3, incEdge: 1, type: 1, end: 2 });
});
test('packId is a non-negative integer for max fields', () => {
  const id = packId(255, 255, 255, 255);
  assert.equal(id, 0xffffffff);
  assert.ok(id >= 0);
});
test('flipId swaps edges and is an involution', () => {
  const id = packId(2, 0, FEATURE.FACE, 1);
  assert.equal(unpackId(flipId(id)).refEdge, 0);
  assert.equal(flipId(flipId(id)), id);
});
test('collideWithIds returns null when apart', () => {
  assert.equal(collideWithIds(sq(0, 0), sq(5, 0)), null);
});
test('two contact points get distinct ids', () => {
  const m = collideWithIds(sq(0, 0), sq(1.8, 0.2));
  assert.ok(m.points.length >= 1);
  const ids = new Set(m.points.map((p) => p.id));
  assert.equal(ids.size, m.points.length);
});
test('ids are stable under a tiny nudge', () => {
  const a = collideWithIds(sq(0, 0), sq(1.9, 0.1)).points.map((p) => p.id).sort();
  const b = collideWithIds(sq(0, 0), sq(1.89, 0.11)).points.map((p) => p.id).sort();
  assert.deepEqual(a, b);
});
test('matchContacts carries impulses over', () => {
  const old = [{ id: 7, normalImpulse: 4, tangentImpulse: 1 }, { id: 9, normalImpulse: 2, tangentImpulse: 0 }];
  const r = matchContacts(old, [{ id: 9 }, { id: 11 }]);
  assert.equal(r.matched, 1);
  assert.equal(r.lost, 1);
  assert.equal(r.points[0].normalImpulse, 2);
  assert.equal(r.points[0].persisted, true);
  assert.equal(r.points[1].normalImpulse, 0);
  assert.equal(r.points[1].persisted, false);
});
test('matchContacts with no history starts cold', () => {
  const r = matchContacts([], [{ id: 1 }]);
  assert.equal(r.matched, 0);
  assert.equal(r.points[0].tangentImpulse, 0);
});
