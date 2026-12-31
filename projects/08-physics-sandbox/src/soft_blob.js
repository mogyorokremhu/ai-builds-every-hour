// Spring-mass soft blob: a ring of point masses around a centre mass, joined by springs (Verlet-style, semi-implicit Euler).

/** Create a blob. opts: { x, y, radius, count, stiffness, damping, mass } */
export function createSoftBlob(opts = {}) {
  const { x = 0, y = 0, radius = 1, count = 12, stiffness = 400, damping = 4, mass = 1 } = opts;
  if (count < 3) throw new RangeError('count must be at least 3');
  if (radius <= 0) throw new RangeError('radius must be positive');
  const pts = [{ x, y, vx: 0, vy: 0, m: mass }];
  for (let i = 0; i < count; i++) {
    const a = (2 * Math.PI * i) / count;
    pts.push({ x: x + radius * Math.cos(a), y: y + radius * Math.sin(a), vx: 0, vy: 0, m: mass });
  }
  const springs = [];
  const link = (i, j, k) => {
    const dx = pts[i].x - pts[j].x, dy = pts[i].y - pts[j].y;
    springs.push({ i, j, rest: Math.hypot(dx, dy), k });
  };
  for (let i = 1; i <= count; i++) {
    link(i, i === count ? 1 : i + 1, stiffness); // rim
    link(0, i, stiffness); // spokes
    link(i, ((i + 1) % count) + 1, stiffness * 0.5); // skip-one braces vs shear
  }
  return { pts, springs, damping, radius, count };
}

/** Advance the blob by dt under gravity {x,y}; floorY clamps points with a bouncy floor. */
export function stepSoftBlob(blob, dt, gravity = { x: 0, y: -9.81 }, floorY = -Infinity, restitution = 0.2) {
  const { pts, springs, damping } = blob;
  const fx = pts.map((p) => gravity.x * p.m), fy = pts.map((p) => gravity.y * p.m);
  for (const s of springs) {
    const a = pts[s.i], b = pts[s.j];
    const dx = b.x - a.x, dy = b.y - a.y;
    const len = Math.hypot(dx, dy) || 1e-9;
    const nx = dx / len, ny = dy / len;
    const rv = (b.vx - a.vx) * nx + (b.vy - a.vy) * ny;
    const f = s.k * (len - s.rest) + damping * rv;
    fx[s.i] += f * nx; fy[s.i] += f * ny;
    fx[s.j] -= f * nx; fy[s.j] -= f * ny;
  }
  pts.forEach((p, n) => {
    p.vx += (fx[n] / p.m) * dt; p.vy += (fy[n] / p.m) * dt;
    p.x += p.vx * dt; p.y += p.vy * dt;
    if (p.y < floorY) { p.y = floorY; if (p.vy < 0) p.vy = -p.vy * restitution; p.vx *= 0.98; }
  });
}

/** Centre of mass. */
export function blobCenter(blob) {
  let m = 0, x = 0, y = 0;
  for (const p of blob.pts) { m += p.m; x += p.m * p.x; y += p.m * p.y; }
  return { x: x / m, y: y / m };
}

/** Area of the rim polygon (shoelace); shrinks when squashed. */
export function blobArea(blob) {
  const r = blob.pts.slice(1);
  let s = 0;
  for (let i = 0; i < r.length; i++) {
    const a = r[i], b = r[(i + 1) % r.length];
    s += a.x * b.y - b.x * a.y;
  }
  return Math.abs(s) / 2;
}

/** Total kinetic energy. */
export function blobKinetic(blob) {
  return blob.pts.reduce((e, p) => e + 0.5 * p.m * (p.vx * p.vx + p.vy * p.vy), 0);
}
