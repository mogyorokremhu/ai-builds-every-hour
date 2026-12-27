// Narrowphase 4.7: raycasts against circles, boxes and convex polygons.
// A ray is { origin, dir, maxT }: hit points are origin + dir * t for 0 <= t <= maxT (dir need not be unit length).
// Result on hit: { t, point, normal } (normal faces back toward the ray origin); null on miss.
import { apply } from './transform.js';
import { boxVertices } from './shapes.js';

const EPS = 1e-12;

/** Ray vs circle (world-space centre). A ray starting inside reports no hit (hollow-from-inside, like Box2D). */
export function raycastCircle(origin, dir, maxT, center, r) {
  const mx = origin.x - center.x, my = origin.y - center.y;
  const a = dir.x * dir.x + dir.y * dir.y;
  if (a < EPS) return null;
  const b = mx * dir.x + my * dir.y;
  const c = mx * mx + my * my - r * r;
  if (c < 0) return null;
  const disc = b * b - a * c;
  if (disc < 0) return null;
  const t = (-b - Math.sqrt(disc)) / a;
  if (t < 0 || t > maxT) return null;
  const point = { x: origin.x + dir.x * t, y: origin.y + dir.y * t };
  return { t, point, normal: { x: (point.x - center.x) / r, y: (point.y - center.y) / r } };
}

/** Ray vs convex polygon (world-space CCW vertices), clipping the ray against each edge half-plane. */
export function raycastPolygon(origin, dir, maxT, verts) {
  let lo = 0, hi = maxT, index = -1;
  const n = verts.length;
  for (let i = 0; i < n; i++) {
    const p = verts[i], q = verts[(i + 1) % n];
    let nx = q.y - p.y, ny = p.x - q.x; // outward normal for CCW winding
    const len = Math.hypot(nx, ny);
    if (len < EPS) continue;
    nx /= len; ny /= len;
    const num = (p.x - origin.x) * nx + (p.y - origin.y) * ny; // distance from origin to edge plane (neg = outside)
    const den = dir.x * nx + dir.y * ny;
    if (Math.abs(den) < EPS) {
      if (num < 0) return null; // parallel and outside
    } else if (den < 0 && num / den > lo) { // entering this half-plane
      lo = num / den; index = i;
    } else if (den > 0 && num / den < hi) { // leaving
      hi = num / den;
    }
    if (hi < lo) return null;
  }
  if (index < 0) return null; // origin inside (or no entering edge)
  const p = verts[index], q = verts[(index + 1) % n];
  const len = Math.hypot(q.x - p.x, q.y - p.y);
  return {
    t: lo,
    point: { x: origin.x + dir.x * lo, y: origin.y + dir.y * lo },
    normal: { x: (q.y - p.y) / len, y: (p.x - q.x) / len },
    edge: index,
  };
}

/** Ray vs a body shape (circle | box | polygon) placed by transform t. Dispatches on shape type. */
export function raycastShape(sh, t, origin, dir, maxT = Infinity) {
  if (sh.type === 'circle') return raycastCircle(origin, dir, maxT, apply(t, sh.center), sh.r);
  const local = sh.type === 'box' ? boxVertices(sh) : sh.verts;
  if (!local) throw new TypeError(`unknown shape ${sh.type}`);
  return raycastPolygon(origin, dir, maxT, local.map((v) => apply(t, v)));
}
