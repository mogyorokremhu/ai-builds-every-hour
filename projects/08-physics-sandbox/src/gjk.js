// Narrowphase 4.6: GJK distance query between two convex vertex sets (world space, any winding).
// Works on the Minkowski difference A - B; each simplex vertex remembers its witness points on A and B.

const dot = (a, b) => a.x * b.x + a.y * b.y;

/** Index of the vertex farthest along direction d. */
export function supportIndex(verts, d) {
  let best = 0, bv = -Infinity;
  for (let i = 0; i < verts.length; i++) {
    const v = dot(verts[i], d);
    if (v > bv) { bv = v; best = i; }
  }
  return best;
}

function makeVertex(A, B, d) {
  const a = A[supportIndex(A, d)];
  const b = B[supportIndex(B, { x: -d.x, y: -d.y })];
  return { a, b, w: { x: a.x - b.x, y: a.y - b.y } };
}

/** Reduce a 2-vertex simplex to the sub-simplex nearest the origin; returns barycentric weights. */
function solve2(s) {
  const [p, q] = s;
  const ex = q.w.x - p.w.x, ey = q.w.y - p.w.y;
  const len2 = ex * ex + ey * ey;
  if (len2 < 1e-24) return { simplex: [p], l: [1] };
  const t = -(p.w.x * ex + p.w.y * ey) / len2;
  if (t <= 0) return { simplex: [p], l: [1] };
  if (t >= 1) return { simplex: [q], l: [1] };
  return { simplex: [p, q], l: [1 - t, t] };
}

/** Reduce a 3-vertex simplex; origin inside the triangle => intersect flag. */
function solve3(s) {
  const [p, q, r] = s;
  const area = (q.w.x - p.w.x) * (r.w.y - p.w.y) - (q.w.y - p.w.y) * (r.w.x - p.w.x);
  const c = (u, v) => u.w.x * v.w.y - u.w.y * v.w.x; // cross of origin-relative points
  const s1 = c(q, r), s2 = c(r, p), s3 = c(p, q);
  const sgn = Math.sign(area) || 1;
  if (s1 * sgn >= 0 && s2 * sgn >= 0 && s3 * sgn >= 0) return { inside: true, simplex: s, l: [s1 / area, s2 / area, s3 / area] };
  // Origin is outside: test each edge, keep the nearest reduced simplex.
  let best = null, bd = Infinity;
  for (const pair of [[p, q], [q, r], [r, p]]) {
    const res = solve2(pair);
    const pt = closest(res);
    const d = pt.x * pt.x + pt.y * pt.y;
    if (d < bd) { bd = d; best = res; }
  }
  return best;
}

function closest(res) {
  let x = 0, y = 0;
  res.simplex.forEach((v, i) => { x += v.w.x * res.l[i]; y += v.w.y * res.l[i]; });
  return { x, y };
}

/**
 * Distance between convex vertex sets A and B.
 * @returns {{distance:number, pointA:{x,y}, pointB:{x,y}, intersecting:boolean, iterations:number}}
 */
export function gjkDistance(A, B, maxIter = 32) {
  let d = { x: B[0].x - A[0].x, y: B[0].y - A[0].y };
  if (d.x === 0 && d.y === 0) d = { x: 1, y: 0 };
  let simplex = [makeVertex(A, B, d)];
  let res = { simplex, l: [1] };
  let it = 0;
  for (; it < maxIter; it++) {
    const pt = closest(res);
    const dist2 = pt.x * pt.x + pt.y * pt.y;
    if (dist2 < 1e-18) break;
    const dir = { x: -pt.x, y: -pt.y };
    const v = makeVertex(A, B, dir);
    // No progress toward the origin => converged.
    if (dot(v.w, dir) - dot(pt, dir) <= 1e-12 * Math.max(1, dist2)) break;
    if (res.simplex.some((u) => u.w.x === v.w.x && u.w.y === v.w.y)) break;
    const next = [...res.simplex, v];
    res = next.length === 2 ? solve2(next) : solve3(next);
    if (res.inside) { it++; break; }
  }
  const pt = closest(res);
  const inside = res.inside === true || pt.x * pt.x + pt.y * pt.y < 1e-18;
  let ax = 0, ay = 0, bx = 0, by = 0;
  res.simplex.forEach((v, i) => { ax += v.a.x * res.l[i]; ay += v.a.y * res.l[i]; bx += v.b.x * res.l[i]; by += v.b.y * res.l[i]; });
  return {
    distance: inside ? 0 : Math.hypot(pt.x, pt.y),
    pointA: { x: ax, y: ay }, pointB: { x: bx, y: by },
    intersecting: inside, iterations: it,
  };
}
