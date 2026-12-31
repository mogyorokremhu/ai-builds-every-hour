// Pressure soft body: a closed ring of point masses inflated by gas pressure (P * V = n constant, isothermal)
// plus edge springs that keep the rim from stretching. No hub or spokes: the shape is held by the gas.

/** Create a pressure body. opts: { x, y, radius, count, pressure, edgeStiffness, damping, mass } */
export function createPressureBody(opts = {}) {
  const { x = 0, y = 0, radius = 1, count = 20, pressure = 1, edgeStiffness = 300, damping = 3, mass = 0.5 } = opts;
  if (count < 3) throw new RangeError('count must be at least 3');
  if (radius <= 0) throw new RangeError('radius must be positive');
  const pts = [];
  for (let i = 0; i < count; i++) {
    const a = (2 * Math.PI * i) / count;
    pts.push({ x: x + radius * Math.cos(a), y: y + radius * Math.sin(a), vx: 0, vy: 0, m: mass });
  }
  const body = { pts, edgeStiffness, damping, rest: 0, gas: 0, count };
  body.rest = Math.hypot(pts[0].x - pts[1].x, pts[0].y - pts[1].y);
  // gas amount n so that pressure == `pressure` at the initial area
  body.gas = pressure * polygonArea(pts);
  return body;
}

/** Signed-free polygon area (shoelace) of the ring. */
export function polygonArea(pts) {
  let s = 0;
  for (let i = 0; i < pts.length; i++) {
    const a = pts[i], b = pts[(i + 1) % pts.length];
    s += a.x * b.y - b.x * a.y;
  }
  return Math.abs(s) / 2;
}

/** Current gas pressure (n / V). */
export function bodyPressure(body) {
  return body.gas / Math.max(polygonArea(body.pts), 1e-9);
}

/** Pump gas in (positive) or let it out (negative). Never goes below zero. */
export function pump(body, amount) {
  body.gas = Math.max(0, body.gas + amount);
}

/** Advance by dt under gravity; floorY is a bouncy floor. */
export function stepPressureBody(body, dt, gravity = { x: 0, y: -9.81 }, floorY = -Infinity, restitution = 0.2) {
  const { pts, count } = body;
  const area = Math.max(polygonArea(pts), 1e-9);
  const P = body.gas / area;
  const orient = signedArea(pts) >= 0 ? 1 : -1;
  const fx = pts.map((p) => gravity.x * p.m), fy = pts.map((p) => gravity.y * p.m);
  for (let i = 0; i < count; i++) {
    const j = (i + 1) % count;
    const a = pts[i], b = pts[j];
    const dx = b.x - a.x, dy = b.y - a.y;
    const len = Math.hypot(dx, dy) || 1e-9;
    // outward normal for a ccw ring is (dy, -dx)/len; force on edge = P * len, shared between its two ends
    const nx = (orient * dy) / len, ny = (-orient * dx) / len;
    const pf = (P * len) / 2;
    fx[i] += nx * pf; fy[i] += ny * pf;
    fx[j] += nx * pf; fy[j] += ny * pf;
    const ux = dx / len, uy = dy / len;
    const rv = (b.vx - a.vx) * ux + (b.vy - a.vy) * uy;
    const f = body.edgeStiffness * (len - body.rest) + body.damping * rv;
    fx[i] += f * ux; fy[i] += f * uy;
    fx[j] -= f * ux; fy[j] -= f * uy;
  }
  pts.forEach((p, n) => {
    p.vx += (fx[n] / p.m) * dt; p.vy += (fy[n] / p.m) * dt;
    p.x += p.vx * dt; p.y += p.vy * dt;
    if (p.y < floorY) { p.y = floorY; if (p.vy < 0) p.vy = -p.vy * restitution; p.vx *= 0.98; }
  });
}

function signedArea(pts) {
  let s = 0;
  for (let i = 0; i < pts.length; i++) {
    const a = pts[i], b = pts[(i + 1) % pts.length];
    s += a.x * b.y - b.x * a.y;
  }
  return s / 2;
}

/** Centre of the ring's points. */
export function pressureCenter(body) {
  const n = body.pts.length;
  return { x: body.pts.reduce((s, p) => s + p.x, 0) / n, y: body.pts.reduce((s, p) => s + p.y, 0) / n };
}
