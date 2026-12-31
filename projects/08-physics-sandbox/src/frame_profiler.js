// Frame profiler (17.3): per-stage timings with rolling averages and a stacked-bar drawer.

/** Rolling per-stage timing collector. `clock` returns milliseconds (injectable for tests). */
export class FrameProfiler {
  constructor({ clock = () => performance.now(), window = 120 } = {}) {
    this.clock = clock; this.window = window;
    this.frames = [];       // each: { stage: ms, ... , total }
    this.current = null; this.open = new Map();
  }
  beginFrame() { this.current = {}; this.open.clear(); this.frameStart = this.clock(); }
  begin(stage) { this.open.set(stage, this.clock()); }
  end(stage) {
    const t0 = this.open.get(stage);
    if (t0 === undefined || !this.current) return 0;
    const dt = this.clock() - t0;
    this.current[stage] = (this.current[stage] || 0) + dt;
    this.open.delete(stage);
    return dt;
  }
  /** Time a function as one stage and return its result. */
  measure(stage, fn) { this.begin(stage); try { return fn(); } finally { this.end(stage); } }
  endFrame() {
    if (!this.current) return null;
    const frame = { ...this.current, total: this.clock() - this.frameStart };
    this.frames.push(frame);
    if (this.frames.length > this.window) this.frames.shift();
    this.current = null;
    return frame;
  }
  stages() {
    const names = new Set();
    for (const f of this.frames) for (const k of Object.keys(f)) if (k !== 'total') names.add(k);
    return [...names];
  }
  average(stage) {
    if (!this.frames.length) return 0;
    return this.frames.reduce((s, f) => s + (f[stage] || 0), 0) / this.frames.length;
  }
  max(stage) { return this.frames.reduce((m, f) => Math.max(m, f[stage] || 0), 0); }
  /** Stages sorted by average cost, with their share of the average total. */
  report() {
    const total = this.average('total');
    return this.stages().map((name) => {
      const avg = this.average(name);
      return { name, avg, max: this.max(name), share: total > 0 ? avg / total : 0 };
    }).sort((a, b) => b.avg - a.avg);
  }
}

const PALETTE = ['#e6194b', '#3cb44b', '#4363d8', '#f58231', '#911eb4', '#46f0f0', '#f032e6', '#bcf60c'];

/** Draw a stacked bar of average stage cost plus a legend. Returns the segments drawn. */
export function drawProfiler(ctx, profiler, x = 8, y = 8, width = 240, height = 16) {
  const rep = profiler.report();
  const total = rep.reduce((s, r) => s + r.avg, 0) || 1;
  const segs = [];
  let cx = x;
  rep.forEach((r, i) => {
    const w = (r.avg / total) * width;
    ctx.fillStyle = PALETTE[i % PALETTE.length];
    ctx.fillRect(cx, y, w, height);
    segs.push({ name: r.name, x: cx, w });
    cx += w;
  });
  ctx.fillStyle = '#fff';
  ctx.font = '11px monospace';
  rep.forEach((r, i) => ctx.fillText(`${r.name} ${r.avg.toFixed(2)}ms (${(r.share * 100).toFixed(0)}%)`, x, y + height + 12 * (i + 1)));
  return segs;
}
