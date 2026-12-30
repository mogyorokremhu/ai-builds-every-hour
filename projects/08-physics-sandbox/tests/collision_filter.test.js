import test from 'node:test';
import assert from 'node:assert/strict';
import { makeFilter, shouldCollide, createLayers, setBodyFilter, clearBodyFilter, bodiesCollide, filterPairs, filterToJSON, filterFromJSON, DEFAULT_FILTER } from '../src/collision_filter.js';
import { createBody } from '../src/body.js';
import { box } from '../src/shapes.js';

test('defaults collide with everything', () => {
  assert.ok(shouldCollide(makeFilter(), makeFilter()));
  assert.deepEqual(makeFilter(), DEFAULT_FILTER);
});

test('masks must accept each other symmetrically', () => {
  const a = makeFilter({ category: 1, mask: 2 });
  const b = makeFilter({ category: 2, mask: 1 });
  const c = makeFilter({ category: 2, mask: 4 });
  assert.ok(shouldCollide(a, b));
  assert.ok(!shouldCollide(a, c)); // c does not accept category 1
  assert.ok(!shouldCollide(c, a));
});

test('groups override masks: positive always, negative never', () => {
  const pos1 = makeFilter({ category: 1, mask: 0, group: 3 });
  const pos2 = makeFilter({ category: 2, mask: 0, group: 3 });
  assert.ok(shouldCollide(pos1, pos2));
  const neg1 = makeFilter({ group: -5 }), neg2 = makeFilter({ group: -5 });
  assert.ok(!shouldCollide(neg1, neg2));
  assert.ok(shouldCollide(neg1, makeFilter({ group: -6 })));
});

test('named layers', () => {
  const L = createLayers(['player', 'enemy', 'wall', 'ghost']);
  assert.equal(L.bits.wall, 4);
  const player = L.filter({ is: 'player', hits: ['wall', 'enemy'] });
  const ghost = L.filter({ is: 'ghost', hits: ['wall'] });
  const wall = L.filter({ is: 'wall' });
  assert.ok(shouldCollide(player, wall));
  assert.ok(shouldCollide(ghost, wall));
  assert.ok(!shouldCollide(player, ghost));
  assert.deepEqual(L.names(5), ['player', 'wall']);
  assert.throws(() => L.filter({ is: 'nope' }), /unknown layer/);
  assert.throws(() => createLayers(['a', 'a']), /duplicate/);
});

test('bodies, pair filtering and JSON round trip', () => {
  const mk = () => createBody({ shapes: [box(0.5)] });
  const a = mk(), b = mk(), c = mk();
  setBodyFilter(a, { category: 1, mask: 1 });
  setBodyFilter(b, { category: 2, mask: 2 });
  assert.ok(!bodiesCollide(a, b));
  assert.ok(bodiesCollide(a, c));
  const ids = new Map([[1, a], [2, b], [3, c]]);
  const kept = filterPairs([[1, 2], [1, 3], [2, 3]], ids);
  assert.deepEqual(kept, [[1, 3]]);
  clearBodyFilter(a);
  assert.ok(bodiesCollide(a, c));
  const f = makeFilter({ category: 8, mask: 0x1f0, group: -2 });
  assert.deepEqual(filterFromJSON(JSON.parse(JSON.stringify(filterToJSON(f)))), f);
});
