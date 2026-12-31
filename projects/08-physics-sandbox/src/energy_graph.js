// Energy and momentum graph (17.2): totals per step, a ring-buffer history and a line-graph drawer.
import { worldCenter } from './body.js';

/** Totals for dynamic bodies: kinetic (linear + rotational), potential m*g*y, momentum and angular momentum about the origin. */
export function measureEnergy(bodies, gravity = { x: 0, y: -10 }) {
  let linear = 0, rotational = 0, potential = 0, px = 0, py = 0, L = 0;
  for (const b of bodies) {
    if (b.type !== 'dynamic' || b.mass <= 0) continue;
    const c = worldCenter(b);
    linear += 0.5 * b.mass * (b.v.x * b.v.x + b.v.y * b.v.y);
    rotational += 0.5 * b.inertia * b.w * b.w;
    potential += -b.mass * (gravity.x * c.x + gravity.y * c.y);
    px += b.mass * b.v.x; py += b.mass * b.v.y;
    L += b.mass * (c.x * b.v.y - c.y * b.v.x) + b.inertia * b.w;
  }
  const kinetic = linear + rotational;
  return { kinetic, potential, total: kinetic + potential, momentum: { x: px, y: py }, speedMomentum: Math.hypot(px, py), angular: L };
}

/** Fixed-capacity history of measurements, oldest dropped first. */
export class EnergyHistory {
  constructor(capacity = 240) { this.capacity = capacity; this.samples = []; }
  push(sample) {
    this.samples.push(sample);
    if (this.samples.length > this.capacity) this.samples.shift();
    return this.samples.length;
  }
  series(key) { return this.samples.map((s) => s[key]); }
  /** Largest relative total-energy change since the first sample (0 if empty / zero start). */
  drift() {
    if (this.samples.length < 2) return 0;
    const e0 = this.samples[0].total;
    if (Math.abs(e0) < 1e-12) return 0;
    return Math.max(...this.samples.map((s) => Math.abs(s.total - e0) / Math.abs(e0)));
  }
  clear() { this.samples.length = 0; }
}

export const GRAPH_STYLE = { kinetic: '#e63946', potential: '#2a9d8f', total: '#f4a261', momentum: '#457b9d', bg: 'rgba(0,0,0,0.5)' };

/** Map a series to screen points inside rect {x,y,w,h}; flat series sit mid-height. Returns [{x,y}]. */
export function seriesPoints(values, rect, lo, hi) {
  const span = hi - lo;
  return values.map((v, i) => ({
    x: rect.x + (values.length < 2 ? 0 : (i / (values.length - 1)) * rect.w),
    y: span <= 0 ? rect.y + rect.h / 2 : rect.y + rect.h - ((v - lo) / span) * rect.h,
  }));
}

/** Draw the chosen series (default kinetic/potential/total) as polylines. Returns the number of lines drawn. */
export function drawEnergyGraph(ctx, history, rect, keys = ['kinetic', 'potential', 'total'], style = {}) {
  const st = { ...GRAPH_STYLE, ...style };
  ctx.fillStyle = st.bg;
  ctx.fillRect(rect.x, rect.y, rect.w, rect.h);
  let lo = Infinity, hi = -Infinity;
  for (const k of keys) for (const v of history.series(k)) { if (v < lo) lo = v; if (v > hi) hi = v; }
  let n = 0;
  for (const k of keys) {
    const pts = seriesPoints(history.series(k), rect, lo, hi);
    if (pts.length < 2) continue;
    ctx.strokeStyle = st[k] ?? '#fff';
    ctx.beginPath();
    pts.forEach((p, i) => (i ? ctx.lineTo(p.x, p.y) : ctx.moveTo(p.x, p.y)));
    ctx.stroke();
    n++;
  }
  return n;
}
