// Rounded shapes and capsules built from convex polygons (corner arcs approximated by segments).
import { polygon } from './polyshape.js';
import { createCompound } from './compound.js';
import { circle, box } from './shapes.js';

/** Convex polygon of a rectangle (half extents hx, hy) with corners rounded by radius r. segs = segments per corner arc. */
export function roundedBox(hx, hy, r, segs = 3, center = { x: 0, y: 0 }) {
  if (hx <= 0 || hy <= 0) throw new RangeError('half extents must be positive');
  if (r < 0 || r > Math.min(hx, hy)) throw new RangeError('radius must be between 0 and min(hx, hy)');
  if (r === 0) segs = 0;
  const corners = [
    { x: hx - r, y: hy - r, a0: 0 },
    { x: -hx + r, y: hy - r, a0: Math.PI / 2 },
    { x: -hx + r, y: -hy + r, a0: Math.PI },
    { x: hx - r, y: -hy + r, a0: 1.5 * Math.PI },
  ];
  const v = [];
  for (const c of corners) {
    if (segs === 0) { v.push({ x: c.x + center.x + Math.sign(c.x || 1) * r, y: c.y + center.y + Math.sign(c.y || 1) * r }); continue; }
    for (let i = 0; i <= segs; i++) {
      const a = c.a0 + ((Math.PI / 2) * i) / segs;
      v.push({ x: c.x + center.x + r * Math.cos(a), y: c.y + center.y + r * Math.sin(a) });
    }
  }
  return polygon(v, v.length);
}

/** Capsule along the x axis: total length 2*(halfLen + r), thickness 2*r. Approximated by a rounded box. */
export function capsule(halfLen, r, segs = 4, center = { x: 0, y: 0 }) {
  return roundedBox(halfLen + r, r, r, segs, center);
}

/** Exact-round capsule as a compound body: two end circles plus a connecting box (parts overlap, so mass is slightly high). */
export function createCapsuleBody(halfLen, r, opts = {}) {
  return createCompound([
    { shape: circle(r), offset: { x: -halfLen, y: 0 } },
    { shape: circle(r), offset: { x: halfLen, y: 0 } },
    { shape: box(halfLen, r) },
  ], opts);
}

/** Area of a true capsule (for comparing against the polygon approximation). */
export function capsuleArea(halfLen, r) {
  return 4 * halfLen * r + Math.PI * r * r;
}

/** Relative area error of the polygon capsule versus the true capsule. */
export function capsuleApproxError(halfLen, r, segs) {
  const p = capsule(halfLen, r, segs);
  let a = 0;
  for (let i = 0; i < p.verts.length; i++) { const u = p.verts[i], w = p.verts[(i + 1) % p.verts.length]; a += u.x * w.y - w.x * u.y; }
  return Math.abs(Math.abs(a / 2) - capsuleArea(halfLen, r)) / capsuleArea(halfLen, r);
}
