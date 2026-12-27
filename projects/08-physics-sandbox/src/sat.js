// Narrowphase 4.3: separating-axis test for convex polygons (world-space, CCW vertices).
// Finds the axis of least penetration on each polygon's edge normals and picks the better one.
// Contact points come from 4.4 (edge clipping); this module only answers "separated?" and "which axis".

/** Outward unit normal of edge i (CCW polygon). */
export function edgeNormal(verts, i) {
  const a = verts[i], b = verts[(i + 1) % verts.length];
  const ex = b.x - a.x, ey = b.y - a.y;
  const len = Math.hypot(ex, ey);
  return { x: ey / len, y: -ex / len };
}

/**
 * For every edge normal of A, find the deepest vertex of B along -normal.
 * Returns the edge with the LARGEST separation (least penetration).
 * @returns {{separation:number, edge:number, normal:{x:number,y:number}}}
 */
export function findMaxSeparation(vertsA, vertsB) {
  let best = -Infinity, bestEdge = 0, bestN = null;
  for (let i = 0; i < vertsA.length; i++) {
    const n = edgeNormal(vertsA, i), a = vertsA[i];
    let min = Infinity;
    for (const v of vertsB) {
      const s = n.x * (v.x - a.x) + n.y * (v.y - a.y);
      if (s < min) min = s;
    }
    if (min > best) { best = min; bestEdge = i; bestN = n; }
  }
  return { separation: best, edge: bestEdge, normal: bestN };
}

/** Index of the edge of `verts` whose outward normal is most anti-parallel to `dir`. */
export function mostAntiParallelEdge(verts, dir) {
  let best = Infinity, bi = 0;
  for (let i = 0; i < verts.length; i++) {
    const n = edgeNormal(verts, i);
    const d = n.x * dir.x + n.y * dir.y;
    if (d < best) { best = d; bi = i; }
  }
  return bi;
}

/**
 * Full SAT between two convex polygons.
 * `reference` names the polygon that owns the chosen axis ('A' or 'B'); the incident edge
 * lives on the other polygon. `normal` always points from A to B. A small tolerance prefers
 * A's axis on near ties so the reference choice does not flicker between frames.
 * @param {number} [margin=0] speculative margin; separations above it report no collision
 * @returns {null | {normal, separation:number, reference:'A'|'B', referenceEdge:number, incidentEdge:number}}
 */
export function satPolygons(vertsA, vertsB, margin = 0) {
  const a = findMaxSeparation(vertsA, vertsB);
  if (a.separation > margin) return null;
  const b = findMaxSeparation(vertsB, vertsA);
  if (b.separation > margin) return null;
  const TOL = 0.1 * 0.005 + 1e-9; // linear-slop style bias toward A
  if (b.separation > a.separation + TOL) {
    return {
      normal: { x: -b.normal.x, y: -b.normal.y },
      separation: b.separation,
      reference: 'B',
      referenceEdge: b.edge,
      incidentEdge: mostAntiParallelEdge(vertsA, b.normal),
    };
  }
  return {
    normal: a.normal,
    separation: a.separation,
    reference: 'A',
    referenceEdge: a.edge,
    incidentEdge: mostAntiParallelEdge(vertsB, a.normal),
  };
}
