// Narrowphase 4.4: reference/incident edge clipping (Sutherland-Hodgman style, Box2D b2CollidePolygons).
// Turns a SAT result (see sat.js) into up to two contact points.
import { satPolygons, edgeNormal } from './sat.js';

/**
 * Clip a 2-point segment against the half-plane dot(n, p) <= offset.
 * Returns the kept points (0-2) with the intersection point substituted where the segment crosses.
 */
export function clipSegmentToPlane(seg, n, offset) {
  const d0 = n.x * seg[0].x + n.y * seg[0].y - offset;
  const d1 = n.x * seg[1].x + n.y * seg[1].y - offset;
  const out = [];
  if (d0 <= 0) out.push({ x: seg[0].x, y: seg[0].y });
  if (d1 <= 0) out.push({ x: seg[1].x, y: seg[1].y });
  if (d0 * d1 < 0) {
    const t = d0 / (d0 - d1);
    out.push({ x: seg[0].x + t * (seg[1].x - seg[0].x), y: seg[0].y + t * (seg[1].y - seg[0].y) });
  }
  return out.slice(0, 2);
}

/**
 * Contact manifold for two convex CCW polygons in world space.
 * Normal points A -> B. Each point: {point (midpoint between surfaces), separation, id}.
 * `id` = (clipped-end tag) so 4.5 can match features across frames.
 * @returns {null | {normal, points: Array, reference:'A'|'B', referenceEdge:number, incidentEdge:number}}
 */
export function collidePolygons(vertsA, vertsB, margin = 0) {
  const sat = satPolygons(vertsA, vertsB, margin);
  if (!sat) return null;
  const flip = sat.reference === 'B';
  const ref = flip ? vertsB : vertsA;
  const inc = flip ? vertsA : vertsB;
  const i1 = sat.referenceEdge, i2 = (i1 + 1) % ref.length;
  const j1 = sat.incidentEdge, j2 = (j1 + 1) % inc.length;
  const v1 = ref[i1], v2 = ref[i2];
  const tx = v2.x - v1.x, ty = v2.y - v1.y;
  const tl = Math.hypot(tx, ty);
  const t = { x: tx / tl, y: ty / tl };
  const n = edgeNormal(ref, i1); // outward normal of the reference face
  // side planes: keep points between v1 and v2 along the tangent
  let seg = [inc[j1], inc[j2]];
  seg = clipSegmentToPlane(seg, { x: -t.x, y: -t.y }, -(t.x * v1.x + t.y * v1.y));
  if (seg.length < 2) return { normal: sat.normal, points: [], reference: sat.reference, referenceEdge: i1, incidentEdge: j1 };
  seg = clipSegmentToPlane(seg, t, t.x * v2.x + t.y * v2.y);
  if (seg.length < 2) return { normal: sat.normal, points: [], reference: sat.reference, referenceEdge: i1, incidentEdge: j1 };
  const front = n.x * v1.x + n.y * v1.y;
  const points = [];
  seg.forEach((p, k) => {
    const sep = n.x * p.x + n.y * p.y - front;
    if (sep <= margin) {
      // midpoint between incident point and its projection on the reference face
      points.push({
        point: { x: p.x - n.x * sep * 0.5, y: p.y - n.y * sep * 0.5 },
        separation: sep,
        id: k,
      });
    }
  });
  return { normal: sat.normal, points, reference: sat.reference, referenceEdge: i1, incidentEdge: j1 };
}
