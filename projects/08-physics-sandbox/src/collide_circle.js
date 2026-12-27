// Narrowphase 4.1: circle vs circle manifold.
// A manifold is { normal, points: [{ point, separation }] } with the normal pointing from A to B.
// An empty `points` array means no contact. `separation` is negative while penetrating.
import { apply } from './transform.js';

/**
 * Manifold between two circles given in world space.
 * @param {{x:number,y:number}} ca centre of A
 * @param {number} ra radius of A
 * @param {{x:number,y:number}} cb centre of B
 * @param {number} rb radius of B
 * @param {number} [margin=0] speculative margin: contacts are kept while gap <= margin
 */
export function circleCircle(ca, ra, cb, rb, margin = 0) {
  const dx = cb.x - ca.x, dy = cb.y - ca.y;
  const rsum = ra + rb;
  const limit = rsum + margin;
  const d2 = dx * dx + dy * dy;
  if (d2 > limit * limit) return { normal: { x: 0, y: 0 }, points: [] };
  const d = Math.sqrt(d2);
  // Coincident centres: pick a stable arbitrary normal.
  const normal = d > 1e-12 ? { x: dx / d, y: dy / d } : { x: 1, y: 0 };
  const separation = d - rsum;
  // Contact point: midpoint of the two surface points along the normal.
  const pa = { x: ca.x + normal.x * ra, y: ca.y + normal.y * ra };
  const pb = { x: cb.x - normal.x * rb, y: cb.y - normal.y * rb };
  return {
    normal,
    points: [{ point: { x: (pa.x + pb.x) / 2, y: (pa.y + pb.y) / 2 }, separation }],
  };
}

/** Same as circleCircle but for two bodies with circle shapes (uses body transforms). */
export function collideBodyCircles(bodyA, shapeA, bodyB, shapeB, margin = 0) {
  return circleCircle(apply(bodyA.xf, shapeA.center), shapeA.r, apply(bodyB.xf, shapeB.center), shapeB.r, margin);
}
