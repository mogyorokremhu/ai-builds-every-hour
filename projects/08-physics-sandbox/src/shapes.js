// Primitive shapes: circle and box. Shapes are plain data in LOCAL body space.
import { apply } from './transform.js';
import { aabb } from './aabb.js';
import { area as polyArea, contains as polyContains } from './polygon.js';
import { inertiaAboutCentroid as polyInertia } from './polyshape.js';

const vertsOf = (sh) => (sh.type === 'box' ? boxVertices(sh) : sh.verts);

/** Circle with radius r and optional local centre. */
export const circle = (r, center = { x: 0, y: 0 }) => {
  if (!(r > 0)) throw new RangeError('circle radius must be > 0');
  return { type: 'circle', r, center: { x: center.x, y: center.y } };
};

/** Box with half extents hx, hy, optional local centre and angle (radians). */
export const box = (hx, hy = hx, center = { x: 0, y: 0 }, angle = 0) => {
  if (!(hx > 0 && hy > 0)) throw new RangeError('box half extents must be > 0');
  return { type: 'box', hx, hy, center: { x: center.x, y: center.y }, angle };
};

/** Corners of a box in local space, counter-clockwise. */
export function boxVertices(b) {
  const c = Math.cos(b.angle), s = Math.sin(b.angle);
  return [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([sx, sy]) => {
    const x = sx * b.hx, y = sy * b.hy;
    return { x: b.center.x + c * x - s * y, y: b.center.y + s * x + c * y };
  });
}

/** Shape area. */
export function area(sh) {
  if (sh.type === 'circle') return Math.PI * sh.r * sh.r;
  if (sh.type === 'box') return 4 * sh.hx * sh.hy;
  if (sh.type === 'polygon') return polyArea(sh.verts);
  throw new TypeError(`unknown shape ${sh.type}`);
}

/** Moment of inertia about the shape centroid for unit density (I = mass * k). */
export function inertiaAboutCentroid(sh, mass) {
  if (sh.type === 'circle') return 0.5 * mass * sh.r * sh.r;
  if (sh.type === 'box') return mass * (4 * sh.hx * sh.hx + 4 * sh.hy * sh.hy) / 12;
  if (sh.type === 'polygon') return polyInertia(sh, mass);
  throw new TypeError(`unknown shape ${sh.type}`);
}

/** Mass data about the BODY origin: { mass, center, inertia } (parallel-axis applied). */
export function massData(sh, density = 1) {
  const mass = density * area(sh);
  const I = inertiaAboutCentroid(sh, mass) + mass * (sh.center.x ** 2 + sh.center.y ** 2);
  return { mass, center: { ...sh.center }, inertia: I };
}

/** World-space AABB of a shape under transform t. */
export function computeAABB(sh, t) {
  if (sh.type === 'circle') {
    const c = apply(t, sh.center);
    return aabb(c.x - sh.r, c.y - sh.r, c.x + sh.r, c.y + sh.r);
  }
  const pts = vertsOf(sh).map((v) => apply(t, v));
  return aabb(
    Math.min(...pts.map((p) => p.x)), Math.min(...pts.map((p) => p.y)),
    Math.max(...pts.map((p) => p.x)), Math.max(...pts.map((p) => p.y)));
}

/** Furthest point of the shape in world direction d (support mapping, used by GJK later). */
export function support(sh, t, d) {
  if (sh.type === 'circle') {
    const c = apply(t, sh.center), len = Math.hypot(d.x, d.y) || 1;
    return { x: c.x + sh.r * d.x / len, y: c.y + sh.r * d.y / len };
  }
  let best = null, bd = -Infinity;
  for (const v of vertsOf(sh)) {
    const w = apply(t, v), dot = w.x * d.x + w.y * d.y;
    if (dot > bd) { bd = dot; best = w; }
  }
  return best;
}

/** Does world point p lie inside the shape? */
export function containsPoint(sh, t, p) {
  if (sh.type === 'polygon') return polyContains(sh.verts.map((v) => apply(t, v)), p);
  const dx = p.x - apply(t, sh.center).x, dy = p.y - apply(t, sh.center).y;
  if (sh.type === 'circle') return dx * dx + dy * dy <= sh.r * sh.r;
  const wa = Math.atan2(t.q.s, t.q.c) + sh.angle;
  const c = Math.cos(wa), s = Math.sin(wa);
  return Math.abs(c * dx + s * dy) <= sh.hx && Math.abs(-s * dx + c * dy) <= sh.hy;
}
