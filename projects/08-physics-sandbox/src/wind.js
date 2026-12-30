// Wind force field: uniform wind plus deterministic sinusoidal gusts and rect/circle wind zones.
// Force on a body is quadratic drag against the *relative* air velocity: F = 0.5 * rho * Cd * A * |u| * u.
import { DYNAMIC, worldCenter, applyForce } from './body.js';

/** Create a wind field. base is the steady wind velocity (m/s); rho the air density. */
export function createWind(base = { x: 0, y: 0 }, rho = 1.2) {
  return { base: { ...base }, rho, gusts: [], zones: [], nextId: 1 };
}

/** Add a gust: wind += dir * amp * sin(2*pi*t/period + phase). Returns its id. */
export function addGust(w, { dir = { x: 1, y: 0 }, amp = 1, period = 4, phase = 0 } = {}) {
  if (!(period > 0)) throw new RangeError('gust period must be > 0');
  const len = Math.hypot(dir.x, dir.y) || 1;
  const g = { id: w.nextId++, dir: { x: dir.x / len, y: dir.y / len }, amp, period, phase };
  w.gusts.push(g);
  return g.id;
}

/** Add a zone with its own wind velocity. mode 'set' replaces the wind inside, 'add' adds to it. */
export function addWindZone(w, o) {
  const shape = o.shape ?? 'rect';
  if (shape !== 'rect' && shape !== 'circle') throw new TypeError(`bad wind zone shape ${shape}`);
  const z = { id: w.nextId++, shape, mode: o.mode ?? 'set', x: o.x, y: o.y, wind: { ...o.wind } };
  if (shape === 'rect') { z.w = o.w; z.h = o.h; if (!(z.w > 0 && z.h > 0)) throw new RangeError('rect needs w,h > 0'); }
  else { z.r = o.r; if (!(z.r > 0)) throw new RangeError('circle needs r > 0'); }
  w.zones.push(z);
  return z.id;
}

const inside = (z, p) => z.shape === 'circle'
  ? (p.x - z.x) ** 2 + (p.y - z.y) ** 2 <= z.r * z.r
  : Math.abs(p.x - z.x) <= z.w / 2 && Math.abs(p.y - z.y) <= z.h / 2;

/** Wind velocity at point p and time t. */
export function windAt(w, p, t = 0) {
  let x = w.base.x, y = w.base.y;
  for (const z of w.zones) {
    if (!inside(z, p)) continue;
    if (z.mode === 'set') { x = z.wind.x; y = z.wind.y; } else { x += z.wind.x; y += z.wind.y; }
  }
  for (const g of w.gusts) {
    const s = g.amp * Math.sin((2 * Math.PI * t) / g.period + g.phase);
    x += g.dir.x * s; y += g.dir.y * s;
  }
  return { x, y };
}

/** Drag force for a body of cross-section area A and drag coefficient cd moving at v in wind u. */
export function dragForce(w, v, u, area = 1, cd = 1) {
  const rx = u.x - v.x, ry = u.y - v.y;
  const k = 0.5 * w.rho * cd * area * Math.hypot(rx, ry);
  return { x: k * rx, y: k * ry };
}

/** Apply wind drag to every dynamic body. Per-body overrides: b.windArea, b.windCd (default 1). */
export function applyWind(bodies, w, t = 0) {
  let n = 0;
  for (const b of bodies) {
    if (b.type !== DYNAMIC) continue;
    const c = worldCenter(b);
    const f = dragForce(w, b.v, windAt(w, c, t), b.windArea ?? 1, b.windCd ?? 1);
    if (f.x === 0 && f.y === 0) continue;
    applyForce(b, f);
    n++;
  }
  return n;
}

/** Terminal speed of a body of mass m falling in still air under gravity g. */
export const terminalSpeed = (w, m, g, area = 1, cd = 1) => Math.sqrt((2 * m * g) / (w.rho * cd * area));

/** Arrow samples for drawing the field on a grid: [{x,y,u,v,speed}]. */
export function windArrows(w, bounds, step, t = 0) {
  const out = [];
  for (let y = bounds.y0; y <= bounds.y1 + 1e-9; y += step)
    for (let x = bounds.x0; x <= bounds.x1 + 1e-9; x += step) {
      const u = windAt(w, { x, y }, t);
      out.push({ x, y, u: u.x, v: u.y, speed: Math.hypot(u.x, u.y) });
    }
  return out;
}

/** JSON round-trip for scene files. */
export const windToJSON = (w) => JSON.parse(JSON.stringify({ base: w.base, rho: w.rho, gusts: w.gusts, zones: w.zones }));
export function windFromJSON(j) {
  const w = createWind(j.base, j.rho);
  for (const g of j.gusts ?? []) addGust(w, g);
  for (const z of j.zones ?? []) addWindZone(w, z);
  return w;
}
