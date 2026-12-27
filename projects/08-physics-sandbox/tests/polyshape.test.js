import test from 'node:test';
import assert from 'node:assert/strict';
import { polygon, regularPolygon, edgeNormals } from '../src/polyshape.js';
import * as S from '../src/shapes.js';
import { xf } from '../src/transform.js';

const near = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} !~ ${b}`);
const rect = (hx, hy, cx = 0, cy = 0) => polygon([
  { x: cx + hx, y: cy + hy }, { x: cx - hx, y: cy + hy }, { x: cx - hx, y: cy - hy }, { x: cx + hx, y: cy - hy }]);

test('polygon validates input and normalises winding', () => {
  assert.throws(() => polygon([{ x: 0, y: 0 }, { x: 1, y: 0 }]), RangeError);
  assert.throws(() => polygon([{ x: 0, y: 0 }, { x: 1, y: 0 }, { x: 2, y: 0 }]), RangeError);
  assert.throws(() => polygon([{ x: 0, y: 0 }, { x: 2, y: 0 }, { x: 1, y: 0.2 }, { x: 2, y: 2 }, { x: 0, y: 2 }]), RangeError);
  const p = rect(1, 1); // given clockwise
  assert.ok(S.area(p) > 0);
  near(S.area(p), 4);
});
test('centroid shift: offset rectangle matches a box mass data', () => {
  const p = rect(1, 2, 5, -3);
  near(p.center.x, 5); near(p.center.y, -3);
  const m = S.massData(p, 2);
  const ref = S.massData(S.box(1, 2, { x: 5, y: -3 }), 2);
  near(m.mass, ref.mass); near(m.inertia, ref.inertia, 1e-8);
});
test('regular polygon inertia approaches a disc', () => {
  const r = 1.5;
  const big = regularPolygon(256, r);
  const disc = S.massData(S.circle(r), 1);
  const m = S.massData(big, 1);
  assert.ok(Math.abs(m.inertia / disc.inertia - 1) < 1e-3);
  assert.ok(Math.abs(m.mass / disc.mass - 1) < 1e-3);
});
test('triangle inertia about centroid', () => {
  const t = polygon([{ x: 0, y: 0 }, { x: 3, y: 0 }, { x: 0, y: 3 }]);
  near(t.center.x, 1); near(t.center.y, 1);
  // I_c = m (a^2+b^2+c^2)/36 for a triangle: sides 3,3,3*sqrt2 -> 36 / 36 = 1 per unit mass
  near(S.inertiaAboutCentroid(t, 4.5), 4.5 * 1);
});
test('aabb, support, containsPoint under a transform', () => {
  const sq = regularPolygon(4, Math.SQRT2, Math.PI / 4); // unit-ish square, half 1
  const t = xf({ x: 10, y: 0 }, 0);
  const bb = S.computeAABB(sq, t);
  near(bb.min.x, 9, 1e-9); near(bb.max.x, 11, 1e-9);
  const s = S.support(sq, t, { x: 1, y: 0 });
  near(s.x, 11, 1e-9);
  assert.ok(S.containsPoint(sq, t, { x: 10.5, y: 0.5 }));
  assert.ok(!S.containsPoint(sq, t, { x: 12, y: 0 }));
});
test('edge normals are unit and point outward', () => {
  const p = rect(1, 1);
  for (const [i, n] of edgeNormals(p).entries()) {
    near(Math.hypot(n.x, n.y), 1);
    const mid = { x: (p.verts[i].x + p.verts[(i + 1) % 4].x) / 2, y: (p.verts[i].y + p.verts[(i + 1) % 4].y) / 2 };
    assert.ok(n.x * mid.x + n.y * mid.y > 0);
  }
});
