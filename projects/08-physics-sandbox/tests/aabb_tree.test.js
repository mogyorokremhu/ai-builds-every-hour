import test from 'node:test';
import assert from 'node:assert/strict';
import { aabb, overlaps } from '../src/aabb.js';
import { createTree, createProxy, destroyProxy, moveProxy, query, treeHeight, treeCost, validate } from '../src/aabb_tree.js';
import { mulberry32 } from '../src/rng.js';

const box = (x, y, s = 1) => aabb(x, y, x + s, y + s);
const hits = (t, b) => { const out = []; query(t, b, (_, d) => { out.push(d); }); return out.sort((a, b2) => a - b2); };

test('empty tree has height -1 and no hits', () => {
  const t = createTree();
  assert.equal(treeHeight(t), -1);
  assert.deepEqual(hits(t, box(0, 0)), []);
  assert.ok(validate(t));
});

test('single proxy found and removed', () => {
  const t = createTree(0);
  const id = createProxy(t, box(0, 0), 7);
  assert.deepEqual(hits(t, box(0.5, 0.5)), [7]);
  destroyProxy(t, id);
  assert.deepEqual(hits(t, box(0.5, 0.5)), []);
  assert.equal(t.leafCount, 0);
});

test('query matches brute force on random boxes', () => {
  const r = mulberry32(5), t = createTree(0), boxes = [];
  for (let i = 0; i < 200; i++) { const b = box(r() * 50, r() * 50, 0.5 + r() * 2); boxes.push(b); createProxy(t, b, i); }
  validate(t);
  for (let k = 0; k < 30; k++) {
    const q = box(r() * 50, r() * 50, 3);
    const expect = boxes.map((b, i) => (overlaps(b, q) ? i : -1)).filter((i) => i >= 0);
    assert.deepEqual(hits(t, q), expect);
  }
});

test('tree stays balanced: height is logarithmic for sorted inserts', () => {
  const t = createTree(0);
  for (let i = 0; i < 256; i++) createProxy(t, box(i * 2, 0), i);
  validate(t);
  assert.ok(treeHeight(t) <= 14, `height ${treeHeight(t)}`);
});

test('moveProxy inside fat box does nothing, outside re-inserts', () => {
  const t = createTree(1);
  const id = createProxy(t, box(0, 0), 0);
  createProxy(t, box(10, 10), 1);
  assert.equal(moveProxy(t, id, box(0.5, 0.5)), false);
  assert.equal(moveProxy(t, id, box(5, 5)), true);
  assert.deepEqual(hits(t, box(5.2, 5.2, 0.2)), [0]);
  validate(t);
});

test('random insert/remove/move keeps invariants', () => {
  const r = mulberry32(11), t = createTree(0.2), live = new Map();
  for (let step = 0; step < 600; step++) {
    const op = r();
    if (op < 0.5 || live.size < 5) {
      const b = box(r() * 40, r() * 40, 1 + r());
      live.set(createProxy(t, b, step), b);
    } else {
      const ids = [...live.keys()], id = ids[Math.floor(r() * ids.length)];
      if (op < 0.75) { destroyProxy(t, id); live.delete(id); }
      else { const b = box(r() * 40, r() * 40, 1); moveProxy(t, id, b, { x: 1, y: 0 }); live.set(id, b); }
    }
  }
  validate(t);
  assert.equal(t.leafCount, live.size);
  for (const [id, b] of live) {
    let found = false;
    query(t, b, (i) => { if (i === id) found = true; });
    assert.ok(found);
  }
});

test('query can stop early', () => {
  const t = createTree(0);
  for (let i = 0; i < 10; i++) createProxy(t, box(0, 0), i);
  let n = 0;
  query(t, box(0, 0), () => { n++; return false; });
  assert.equal(n, 1);
});

test('treeCost is positive for multiple leaves', () => {
  const t = createTree(0);
  createProxy(t, box(0, 0)); createProxy(t, box(5, 5));
  assert.ok(treeCost(t) > 0);
});
