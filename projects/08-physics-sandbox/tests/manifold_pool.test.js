import test from 'node:test';
import assert from 'node:assert/strict';
import { createPool, acquire, release, outstanding, createManifoldArena, newManifold, addPoint, endFrame, pooledCircleCircle, poolStats } from '../src/manifold_pool.js';
import { circleCircle } from '../src/collide_circle.js';

test('generic pool reuses released objects', () => {
  const p = createPool(() => ({ v: 0 }), (o) => { o.v = 0; });
  const a = acquire(p); a.v = 9;
  assert.equal(outstanding(p), 1);
  release(p, a);
  const b = acquire(p);
  assert.equal(a, b); assert.equal(b.v, 0); assert.equal(p.created, 1);
});

test('arena recycles manifolds and points across frames', () => {
  const ar = createManifoldArena();
  for (let f = 0; f < 5; f++) {
    for (let i = 0; i < 10; i++) { const m = newManifold(ar, 0, 1); addPoint(ar, m, i, 0, -0.1); addPoint(ar, m, i + 1, 0, -0.2); }
    endFrame(ar);
  }
  const s = poolStats(ar);
  assert.equal(s.manifolds.created, 10); assert.equal(s.points.created, 20);
  assert.equal(s.manifolds.reused, 40); assert.equal(s.peakManifolds, 10);
  assert.equal(outstanding(ar.manifolds), 0);
});

test('recycled manifold starts clean', () => {
  const ar = createManifoldArena();
  const m = newManifold(ar, 1, 0); addPoint(ar, m, 3, 4, -1); endFrame(ar);
  const m2 = newManifold(ar, 0, 1);
  assert.equal(m2.points.length, 0); assert.equal(m2.count, 0); assert.deepEqual(m2.normal, { x: 0, y: 1 });
});

test('pooled circle collision matches the allocating version', () => {
  const ar = createManifoldArena();
  const a = { x: 0, y: 0 }, b = { x: 1.5, y: 0.5 };
  const ref = circleCircle(a, 1, b, 1);
  const m = pooledCircleCircle(ar, a, 1, b, 1);
  assert.ok(ref && m);
  assert.ok(Math.abs(m.normal.x - ref.normal.x) < 1e-12 && Math.abs(m.normal.y - ref.normal.y) < 1e-12);
  assert.ok(Math.abs(m.points[0].separation - ref.points[0].separation) < 1e-12);
  assert.equal(pooledCircleCircle(ar, a, 1, { x: 9, y: 0 }, 1), null);
});
