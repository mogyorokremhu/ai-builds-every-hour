import test from 'node:test';
import assert from 'node:assert/strict';
import { createTree, createProxy, treeHeight } from '../src/aabb_tree.js';
import { aabb } from '../src/aabb.js';
import { Camera } from '../src/camera.js';
import { flattenTree, depthHistogram, drawTree } from '../src/tree_viz.js';

const box = (x, y) => aabb({ x, y }, { x: x + 1, y: y + 1 });
const build = (n) => { const t = createTree(0); for (let i = 0; i < n; i++) createProxy(t, box(i * 3, (i % 3) * 2), i); return t; };

test('empty tree flattens to nothing', () => assert.deepEqual(flattenTree(createTree()), []));

test('node count is 2n-1 and leaves equal n', () => {
  const t = build(7), f = flattenTree(t);
  assert.equal(f.length, 13); assert.equal(f.filter((e) => e.leaf).length, 7);
  assert.equal(f[0].depth, 0);
});

test('histogram matches height and sums to node count', () => {
  const t = build(8), h = depthHistogram(t);
  assert.equal(h.length, treeHeight(t) + 1); assert.equal(h.reduce((a, b) => a + b, 0), 15);
});

test('drawTree strokes one rect per node and honours maxDepth', () => {
  const calls = [];
  const ctx = { strokeRect: (...a) => calls.push(a), set strokeStyle(v) {}, set lineWidth(v) {} };
  const cam = new Camera();
  const t = build(4);
  assert.equal(drawTree(ctx, cam, t), 7);
  assert.equal(drawTree(ctx, cam, t, { maxDepth: 0 }), 1);
});
