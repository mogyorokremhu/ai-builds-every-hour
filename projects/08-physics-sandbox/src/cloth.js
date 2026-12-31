// Cloth grid: a rectangular mesh of point masses with structural, shear and bend springs; pinned points stay fixed.

/** Create a cloth. opts: { x, y, cols, rows, spacing, stiffness, bendStiffness, damping, mass, pins } where pins is 'corners' | 'top' | 'none' | [[c,r],...] */
export function createCloth(opts = {}) {
  const { x = 0, y = 0, cols = 10, rows = 10, spacing = 0.2, stiffness = 800, bendStiffness = 200, damping = 3, mass = 0.1, pins = 'corners' } = opts;
  if (cols < 2 || rows < 2) throw new RangeError('cloth needs at least 2x2 points');
  if (spacing <= 0) throw new RangeError('spacing must be positive');
  const pts = [];
  for (let r = 0; r < rows; r++)
    for (let c = 0; c < cols; c++) pts.push({ x: x + c * spacing, y: y - r * spacing, vx: 0, vy: 0, m: mass, pinned: false });
  const idx = (c, r) => r * cols + c;
  const springs = [];
  const link = (a, b, k) => {
    const p = pts[a], q = pts[b];
    springs.push({ i: a, j: b, rest: Math.hypot(q.x - p.x, q.y - p.y), k });
  };
  for (let r = 0; r < rows; r++)
    for (let c = 0; c < cols; c++) {
      if (c + 1 < cols) link(idx(c, r), idx(c + 1, r), stiffness);
      if (r + 1 < rows) link(idx(c, r), idx(c, r + 1), stiffness);
      if (c + 1 < cols && r + 1 < rows) {
        link(idx(c, r), idx(c + 1, r + 1), stiffness * 0.5);
        link(idx(c + 1, r), idx(c, r + 1), stiffness * 0.5);
      }
      if (c + 2 < cols) link(idx(c, r), idx(c + 2, r), bendStiffness);
      if (r + 2 < rows) link(idx(c, r), idx(c, r + 2), bendStiffness);
    }
  const cloth = { pts, springs, cols, rows, spacing, damping, idx };
  let list = [];
  if (pins === 'corners') list = [[0, 0], [cols - 1, 0], [0, rows - 1], [cols - 1, rows - 1]];
  else if (pins === 'top') for (let c = 0; c < cols; c++) list.push([c, 0]);
  else if (Array.isArray(pins)) list = pins;
  for (const [c, r] of list) pinPoint(cloth, c, r, true);
  return cloth;
}

/** Pin or unpin the point at grid cell (c, r). */
export function pinPoint(cloth, c, r, pinned = true) {
  if (c < 0 || r < 0 || c >= cloth.cols || r >= cloth.rows) throw new RangeError('cell outside cloth');
  const p = cloth.pts[cloth.idx(c, r)];
  p.pinned = pinned;
  if (pinned) { p.vx = 0; p.vy = 0; }
}

/** Advance the cloth by dt (semi-implicit Euler with spring damping). */
export function stepCloth(cloth, dt, gravity = { x: 0, y: -9.81 }) {
  const { pts, springs, damping } = cloth;
  const fx = pts.map((p) => gravity.x * p.m), fy = pts.map((p) => gravity.y * p.m);
  for (const s of springs) {
    const a = pts[s.i], b = pts[s.j];
    const dx = b.x - a.x, dy = b.y - a.y;
    const len = Math.hypot(dx, dy) || 1e-9;
    const nx = dx / len, ny = dy / len;
    const f = s.k * (len - s.rest) + damping * ((b.vx - a.vx) * nx + (b.vy - a.vy) * ny);
    fx[s.i] += f * nx; fy[s.i] += f * ny;
    fx[s.j] -= f * nx; fy[s.j] -= f * ny;
  }
  pts.forEach((p, n) => {
    if (p.pinned) return;
    p.vx += (fx[n] / p.m) * dt; p.vy += (fy[n] / p.m) * dt;
    p.x += p.vx * dt; p.y += p.vy * dt;
  });
}

/** Largest stretch ratio (current / rest length) over structural springs (rest == spacing). */
export function maxStretch(cloth) {
  let m = 0;
  for (const s of cloth.springs) {
    if (Math.abs(s.rest - cloth.spacing) > 1e-9) continue;
    const a = cloth.pts[s.i], b = cloth.pts[s.j];
    m = Math.max(m, Math.hypot(b.x - a.x, b.y - a.y) / s.rest);
  }
  return m;
}

/** Lowest point's y. */
export function lowestY(cloth) {
  return Math.min(...cloth.pts.map((p) => p.y));
}

/** Total kinetic energy of the free points. */
export function clothKinetic(cloth) {
  return cloth.pts.reduce((e, p) => e + 0.5 * p.m * (p.vx * p.vx + p.vy * p.vy), 0);
}

/** Cut every spring touching point (c, r); returns how many were removed. */
export function tearAt(cloth, c, r) {
  const n = cloth.idx(c, r), before = cloth.springs.length;
  cloth.springs = cloth.springs.filter((s) => s.i !== n && s.j !== n);
  return before - cloth.springs.length;
}
