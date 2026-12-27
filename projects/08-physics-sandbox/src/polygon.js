// Polygon utilities on arrays of {x, y} vertices.
import { cross, sub } from './vec2.js';

/** Signed area (positive when vertices are counter-clockwise). */
export function signedArea(pts) {
  let a = 0;
  for (let i = 0, n = pts.length; i < n; i++) {
    const p = pts[i], q = pts[(i + 1) % n];
    a += p.x * q.y - q.x * p.y;
  }
  return a / 2;
}
export const area = (pts) => Math.abs(signedArea(pts));
/** True when vertices wind counter-clockwise. */
export const isCCW = (pts) => signedArea(pts) > 0;
/** Copy of the polygon wound counter-clockwise. */
export const toCCW = (pts) => (isCCW(pts) ? pts.slice() : pts.slice().reverse());
/** Area centroid; falls back to the vertex average for degenerate polygons. */
export function centroid(pts) {
  const a = signedArea(pts);
  if (Math.abs(a) < 1e-12) {
    const n = pts.length || 1;
    return { x: pts.reduce((s, p) => s + p.x, 0) / n, y: pts.reduce((s, p) => s + p.y, 0) / n };
  }
  let cx = 0, cy = 0;
  for (let i = 0, n = pts.length; i < n; i++) {
    const p = pts[i], q = pts[(i + 1) % n], c = p.x * q.y - q.x * p.y;
    cx += (p.x + q.x) * c; cy += (p.y + q.y) * c;
  }
  return { x: cx / (6 * a), y: cy / (6 * a) };
}
/** True when every turn goes the same way (collinear points allowed). */
export function isConvex(pts) {
  let sign = 0;
  for (let i = 0, n = pts.length; i < n; i++) {
    const c = cross(sub(pts[(i + 1) % n], pts[i]), sub(pts[(i + 2) % n], pts[(i + 1) % n]));
    if (c !== 0) { if (sign !== 0 && Math.sign(c) !== sign) return false; sign = Math.sign(c); }
  }
  return true;
}
/** Convex hull (Andrew monotone chain), counter-clockwise, collinear points dropped. */
export function convexHull(points) {
  const p = points.slice().sort((a, b) => a.x - b.x || a.y - b.y);
  if (p.length < 3) return p;
  const turn = (o, a, b) => (a.x - o.x) * (b.y - o.y) - (a.y - o.y) * (b.x - o.x);
  const build = (arr) => {
    const h = [];
    for (const q of arr) {
      while (h.length >= 2 && turn(h[h.length - 2], h[h.length - 1], q) <= 0) h.pop();
      h.push(q);
    }
    h.pop();
    return h;
  };
  return build(p).concat(build(p.slice().reverse()));
}
/** Point-in-polygon by ray casting. */
export function contains(pts, pt) {
  let inside = false;
  for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) {
    const a = pts[i], b = pts[j];
    if ((a.y > pt.y) !== (b.y > pt.y) && pt.x < ((b.x - a.x) * (pt.y - a.y)) / (b.y - a.y) + a.x) inside = !inside;
  }
  return inside;
}
