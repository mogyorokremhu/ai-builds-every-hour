import test from 'node:test';
import assert from 'node:assert/strict';
import { gjkDistance, supportIndex } from '../src/gjk.js';

const near = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} !~ ${b}`);
const sq = (cx, cy, h = 1) => [
  { x: cx - h, y: cy - h }, { x: cx + h, y: cy - h }, { x: cx + h, y: cy + h }, { x: cx - h, y: cy + h },
];
const rot = (v, t) => v.map((p) => ({ x: p.x * Math.cos(t) - p.y * Math.sin(t), y: p.x * Math.sin(t) + p.y * Math.cos(t) }));

test('supportIndex picks the farthest vertex', () => {
  assert.equal(supportIndex(sq(0, 0), { x: 1, y: 1 }), 2);
});
test('face-to-face squares', () => {
  const r = gjkDistance(sq(0, 0), sq(5, 0));
  near(r.distance, 3); assert.equal(r.intersecting, false);
  near(r.pointA.x, 1); near(r.pointB.x, 4);
});
test('corner-to-corner squares', () => {
  const r = gjkDistance(sq(0, 0), sq(4, 4));
  near(r.distance, Math.hypot(2, 2));
  near(r.pointA.x, 1); near(r.pointA.y, 1); near(r.pointB.x, 3); near(r.pointB.y, 3);
});
test('overlapping squares intersect with distance 0', () => {
  const r = gjkDistance(sq(0, 0), sq(1, 0.5));
  assert.equal(r.intersecting, true); near(r.distance, 0);
});
test('contained polygon intersects', () => {
  assert.equal(gjkDistance(sq(0, 0, 3), sq(0.2, 0.1, 0.5)).intersecting, true);
});
test('triangle vs square matches hand distance', () => {
  const tri = [{ x: 4, y: 0 }, { x: 6, y: -1 }, { x: 6, y: 1 }];
  near(gjkDistance(sq(0, 0), tri).distance, 3);
});
test('symmetric in argument order', () => {
  const a = rot(sq(0, 0), 0.4), b = rot(sq(5, 2), -0.9);
  near(gjkDistance(a, b).distance, gjkDistance(b, a).distance, 1e-9);
});
test('rotated diamond edge-to-vertex', () => {
  const d = rot(sq(5, 0, 1), Math.PI / 4); // vertex pointing at the origin side
  const r = gjkDistance(sq(0, 0), d);
  near(r.distance, 5 - Math.SQRT2 - 1, 1e-9);
});
test('agrees with brute-force sampling on random pairs', () => {
  let s = 12345; const rnd = () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
  for (let k = 0; k < 30; k++) {
    const a = rot(sq(0, 0, 1 + rnd()), rnd() * 6), b = rot(sq(4 + rnd() * 3, rnd() * 4 - 2, 1), rnd() * 6);
    const r = gjkDistance(a, b);
    if (r.intersecting) continue;
    near(Math.hypot(r.pointA.x - r.pointB.x, r.pointA.y - r.pointB.y), r.distance, 1e-9);
    // brute force: vertex-to-edge distances
    let best = Infinity;
    const seg = (p, u, v) => { const ex = v.x - u.x, ey = v.y - u.y; const t = Math.max(0, Math.min(1, ((p.x - u.x) * ex + (p.y - u.y) * ey) / (ex * ex + ey * ey))); return Math.hypot(p.x - u.x - t * ex, p.y - u.y - t * ey); };
    for (const p of a) for (let i = 0; i < b.length; i++) best = Math.min(best, seg(p, b[i], b[(i + 1) % b.length]));
    for (const p of b) for (let i = 0; i < a.length; i++) best = Math.min(best, seg(p, a[i], a[(i + 1) % a.length]));
    near(r.distance, best, 1e-7);
  }
});
