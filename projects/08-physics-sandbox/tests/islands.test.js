import test from 'node:test';
import assert from 'node:assert/strict';
import { UnionFind, buildIslands } from '../src/islands.js';
import { createBody, STATIC, KINEMATIC } from '../src/body.js';
import { box } from '../src/shapes.js';

const dyn = () => createBody({ shapes: [box(0.5)] });
const link = (a, b) => ({ bodyA: a, bodyB: b });

test('union-find merges and counts sets', () => {
  const uf = new UnionFind(5);
  assert.ok(uf.union(0, 1)); assert.ok(uf.union(1, 2));
  assert.ok(!uf.union(0, 2));
  assert.ok(uf.connected(0, 2)); assert.ok(!uf.connected(0, 3));
  assert.equal(uf.count, 3);
});

test('chain of touching bodies is one island', () => {
  const [a, b, c, d] = [dyn(), dyn(), dyn(), dyn()];
  const isl = buildIslands([a, b, c, d], [link(a, b), link(b, c)]);
  assert.equal(isl.length, 2);
  assert.deepEqual(isl[0].bodies, [a, b, c]);
  assert.equal(isl[0].contacts.length, 2);
  assert.deepEqual(isl[1].bodies, [d]);
});

test('static ground does not join islands', () => {
  const g = createBody({ type: STATIC, shapes: [box(5, 0.5)] });
  const [a, b] = [dyn(), dyn()];
  const isl = buildIslands([g, a, b], [link(g, a), link(b, g)]);
  assert.equal(isl.length, 2);
  assert.equal(isl[0].contacts.length, 1);
  assert.ok(isl.every((i) => !i.bodies.includes(g)));
});

test('kinematic bodies do not join islands and static-static contacts are ignored', () => {
  const k = createBody({ type: KINEMATIC, shapes: [box(1)] });
  const g = createBody({ type: STATIC, shapes: [box(1)] });
  const [a, b] = [dyn(), dyn()];
  const isl = buildIslands([k, g, a, b], [link(k, a), link(k, b), link(k, g)]);
  assert.equal(isl.length, 2);
  assert.equal(isl.reduce((n, i) => n + i.contacts.length, 0), 2);
});

test('contacts with unknown bodies are skipped; isolated body forms its own island', () => {
  const a = dyn(), stray = dyn();
  const isl = buildIslands([a], [link(a, stray)]);
  assert.equal(isl.length, 1);
  assert.equal(isl[0].contacts.length, 0);
});
