// AABB: axis-aligned bounding box {min:{x,y}, max:{x,y}}.

/** Create a box from corner coordinates (corners are sorted). */
export function aabb(x0 = 0, y0 = 0, x1 = 0, y1 = 0) {
  return { min: { x: Math.min(x0, x1), y: Math.min(y0, y1) }, max: { x: Math.max(x0, x1), y: Math.max(y0, y1) } };
}
/** Box from centre and half extents. */
export const fromCenter = (c, hx, hy = hx) => aabb(c.x - hx, c.y - hy, c.x + hx, c.y + hy);
/** Smallest box containing all points. */
export function fromPoints(pts) {
  let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
  for (const p of pts) {
    if (p.x < x0) x0 = p.x; if (p.x > x1) x1 = p.x;
    if (p.y < y0) y0 = p.y; if (p.y > y1) y1 = p.y;
  }
  return aabb(x0, y0, x1, y1);
}
/** Smallest box containing both a and b. */
export const union = (a, b) => aabb(
  Math.min(a.min.x, b.min.x), Math.min(a.min.y, b.min.y),
  Math.max(a.max.x, b.max.x), Math.max(a.max.y, b.max.y));
/** Overlap region, or null when disjoint (touching edges count as overlap). */
export function intersection(a, b) {
  const x0 = Math.max(a.min.x, b.min.x), y0 = Math.max(a.min.y, b.min.y);
  const x1 = Math.min(a.max.x, b.max.x), y1 = Math.min(a.max.y, b.max.y);
  return x0 > x1 || y0 > y1 ? null : aabb(x0, y0, x1, y1);
}
export const overlaps = (a, b) =>
  a.min.x <= b.max.x && b.min.x <= a.max.x && a.min.y <= b.max.y && b.min.y <= a.max.y;
/** True when box a fully contains box b. */
export const containsBox = (a, b) =>
  a.min.x <= b.min.x && a.min.y <= b.min.y && a.max.x >= b.max.x && a.max.y >= b.max.y;
export const containsPoint = (a, p) =>
  p.x >= a.min.x && p.x <= a.max.x && p.y >= a.min.y && p.y <= a.max.y;
/** Grow the box by margin on every side (negative shrinks). */
export const fatten = (a, m) => aabb(a.min.x - m, a.min.y - m, a.max.x + m, a.max.y + m);
export const width = (a) => a.max.x - a.min.x;
export const height = (a) => a.max.y - a.min.y;
export const area = (a) => width(a) * height(a);
/** Perimeter (used as the surface-area heuristic in the AABB tree). */
export const perimeter = (a) => 2 * (width(a) + height(a));
export const center = (a) => ({ x: (a.min.x + a.max.x) / 2, y: (a.min.y + a.max.y) / 2 });
export const extents = (a) => ({ x: width(a) / 2, y: height(a) / 2 });
/** Four corners, counter-clockwise from min. */
export const corners = (a) => [
  { x: a.min.x, y: a.min.y }, { x: a.max.x, y: a.min.y },
  { x: a.max.x, y: a.max.y }, { x: a.min.x, y: a.max.y }];
/** Bounding box of this box after a transform (see transform.js). */
export function transformed(a, t, apply) {
  return fromPoints(corners(a).map((c) => apply(t, c)));
}
