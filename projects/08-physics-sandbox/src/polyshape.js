// Convex polygon shape: local-space vertices, centroid shift and exact inertia.
import { toCCW, isConvex, area as polyArea, centroid } from './polygon.js';

/** Convex polygon from >= 3 local vertices (any winding). Stored CCW with its centroid as `center`. */
export function polygon(verts, maxVerts = 16) {
  if (!Array.isArray(verts) || verts.length < 3) throw new RangeError('polygon needs at least 3 vertices');
  if (verts.length > maxVerts) throw new RangeError(`polygon has more than ${maxVerts} vertices`);
  const v = toCCW(verts.map((p) => ({ x: p.x, y: p.y })));
  if (polyArea(v) < 1e-12) throw new RangeError('polygon is degenerate (zero area)');
  if (!isConvex(v)) throw new RangeError('polygon must be convex');
  return { type: 'polygon', verts: v, center: centroid(v) };
}

/** Regular n-gon of circumradius r (handy for tests and scenes). */
export function regularPolygon(n, r, rotation = 0) {
  if (n < 3) throw new RangeError('regular polygon needs n >= 3');
  const v = [];
  for (let i = 0; i < n; i++) {
    const a = rotation + (2 * Math.PI * i) / n;
    v.push({ x: r * Math.cos(a), y: r * Math.sin(a) });
  }
  return polygon(v, Math.max(16, n));
}

/** Polar moment of the polygon about the LOCAL ORIGIN for the given density (triangle fan). */
export function inertiaAboutOrigin(verts, density = 1) {
  let sum = 0;
  for (let i = 0; i < verts.length; i++) {
    const p = verts[i], q = verts[(i + 1) % verts.length];
    const cr = p.x * q.y - p.y * q.x;
    sum += cr * (p.x * p.x + p.y * p.y + p.x * q.x + p.y * q.y + q.x * q.x + q.y * q.y);
  }
  return (density * sum) / 12;
}

/** Inertia about the polygon centroid for the given total mass. */
export function inertiaAboutCentroid(poly, mass) {
  const a = polyArea(poly.verts);
  const c = poly.center;
  return mass * (inertiaAboutOrigin(poly.verts, 1) / a - (c.x * c.x + c.y * c.y));
}

/** Outward unit edge normals (CCW winding), edge i runs verts[i] -> verts[i+1]. */
export function edgeNormals(poly) {
  const n = poly.verts.length;
  return poly.verts.map((p, i) => {
    const q = poly.verts[(i + 1) % n];
    const dx = q.x - p.x, dy = q.y - p.y, len = Math.hypot(dx, dy);
    return { x: dy / len, y: -dx / len };
  });
}
