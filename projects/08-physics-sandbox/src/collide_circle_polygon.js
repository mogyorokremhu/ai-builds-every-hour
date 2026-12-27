// Narrowphase 4.2: circle vs convex polygon manifold.
// Manifold shape matches collide_circle.js: { normal, points: [{ point, separation }] }.
// `circlePolygon` returns a normal pointing from the circle (A) to the polygon (B).
import { apply } from './transform.js';
import { boxVertices } from './shapes.js';

/**
 * @param {{x:number,y:number}} c circle centre (world)
 * @param {number} r circle radius
 * @param {{x:number,y:number}[]} verts convex polygon vertices in world space, CCW
 * @param {number} [margin=0] speculative margin
 */
export function circlePolygon(c, r, verts, margin = 0) {
  const none = { normal: { x: 0, y: 0 }, points: [] };
  const n = verts.length;
  // Find the edge with the largest signed distance to the centre (outward normals for CCW).
  let best = -Infinity, bi = 0, bn = null;
  for (let i = 0; i < n; i++) {
    const a = verts[i], b = verts[(i + 1) % n];
    const ex = b.x - a.x, ey = b.y - a.y;
    const len = Math.hypot(ex, ey);
    const nx = ey / len, ny = -ex / len;
    const s = nx * (c.x - a.x) + ny * (c.y - a.y);
    if (s > best) { best = s; bi = i; bn = { x: nx, y: ny }; }
  }
  if (best > r + margin) return none;

  const a = verts[bi], b = verts[(bi + 1) % n];
  const ex = b.x - a.x, ey = b.y - a.y;
  const e2 = ex * ex + ey * ey;
  const t = ((c.x - a.x) * ex + (c.y - a.y) * ey) / e2;

  // Centre inside the polygon, or in the edge's face region: use the edge normal.
  if (best < 1e-12 || (t >= 0 && t <= 1)) {
    const polyPt = { x: c.x - bn.x * best, y: c.y - bn.y * best }; // on the edge line
    const circPt = { x: c.x - bn.x * r, y: c.y - bn.y * r };
    // normal A(circle) -> B(polygon) is the inward edge normal
    return {
      normal: { x: -bn.x, y: -bn.y },
      points: [{ point: { x: (polyPt.x + circPt.x) / 2, y: (polyPt.y + circPt.y) / 2 }, separation: best - r }],
    };
  }

  // Vertex region.
  const v = t < 0 ? a : b;
  const dx = c.x - v.x, dy = c.y - v.y;
  const d = Math.hypot(dx, dy);
  if (d > r + margin) return none;
  const nx = dx / d, ny = dy / d; // polygon -> circle
  const circPt = { x: c.x - nx * r, y: c.y - ny * r };
  return {
    normal: { x: -nx, y: -ny },
    points: [{ point: { x: (v.x + circPt.x) / 2, y: (v.y + circPt.y) / 2 }, separation: d - r }],
  };
}

/** Reverse a manifold so the normal points from the other body (swap A and B). */
export function flipManifold(m) {
  return { normal: { x: -m.normal.x, y: -m.normal.y }, points: m.points };
}

/** World-space vertices of a polygon or box shape on a body. */
export function worldVerts(body, shape) {
  const local = shape.type === 'box' ? boxVertices(shape) : shape.verts;
  return local.map((p) => apply(body.xf, p));
}

/** Circle body shape vs polygon/box body shape (normal A=circle -> B=polygon). */
export function collideBodyCirclePolygon(bodyA, circ, bodyB, poly, margin = 0) {
  return circlePolygon(apply(bodyA.xf, circ.center), circ.r, worldVerts(bodyB, poly), margin);
}

/** Polygon/box (A) vs circle (B): same contact with the normal flipped to point A -> B. */
export function collideBodyPolygonCircle(bodyA, poly, bodyB, circ, margin = 0) {
  return flipManifold(collideBodyCirclePolygon(bodyB, circ, bodyA, poly, margin));
}
