import test from 'node:test';
import assert from 'node:assert/strict';
import { queryPoint, queryAABB, pickBody, bodiesInAABB } from '../src/queries.js';
import { createWorld, addBody } from '../src/world.js';
import { createBody } from '../src/body.js';
import { circle, box } from '../src/shapes.js';
import { aabb } from '../src/aabb.js';

function scene() {
  const w = createWorld();
  const a = addBody(w, createBody({ position: { x: 0, y: 0 }, shapes: [circle(1)] }));
  const b = addBody(w, createBody({ position: { x: 5, y: 0 }, shapes: [box(1, 1)] }));
  const c = addBody(w, createBody({ position: { x: 0.5, y: 0 }, shapes: [box(2, 0.5), circle(0.25, { x: 3, y: 3 })] }));
  return { w, a, b, c };
}

test('queryPoint finds all containing shapes', () => {
  const { w, a, c } = scene();
  const hits = queryPoint(w, { x: 0.2, y: 0 });
  assert.deepEqual(hits.map((h) => h.body), [a, c]);
});
test('queryPoint misses empty space and respects rotated boxes', () => {
  const { w } = scene();
  assert.equal(queryPoint(w, { x: 20, y: 20 }).length, 0);
  const w2 = createWorld();
  addBody(w2, createBody({ position: { x: 0, y: 0 }, angle: Math.PI / 4, shapes: [box(2, 0.1)] }));
  assert.equal(queryPoint(w2, { x: 1, y: 1 }).length, 1);
  assert.equal(queryPoint(w2, { x: 1, y: -1 }).length, 0);
});
test('queryPoint reports shape index', () => {
  const { w, c } = scene();
  const h = queryPoint(w, { x: 3.5, y: 3 });
  assert.equal(h.length, 1); assert.equal(h[0].body, c); assert.equal(h[0].index, 1);
});
test('queryAABB uses box overlap, touching counts', () => {
  const { w, b } = scene();
  const hits = queryAABB(w, aabb(2.6, -5, 3.2, 2));
  assert.equal(hits.length, 0);
  assert.deepEqual(queryAABB(w, aabb(3.9, -5, 4, 5)).map((h) => h.body), [b]);
});
test('bodiesInAABB dedupes multi-shape bodies', () => {
  const { w, a, c } = scene();
  const bodies = bodiesInAABB(w, aabb(-10, -10, 10, 10));
  assert.equal(bodies.length, 3);
  assert.equal(bodies.filter((x) => x === c).length, 1);
  assert.ok(bodies.includes(a));
});
test('pickBody returns topmost and honours filter', () => {
  const { w, a, c } = scene();
  assert.equal(pickBody(w, { x: 0.2, y: 0 }), c);
  assert.equal(pickBody(w, { x: 0.2, y: 0 }, { filter: (b) => b !== c }), a);
  assert.equal(pickBody(w, { x: 50, y: 0 }), null);
});
