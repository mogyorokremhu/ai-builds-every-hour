// Phase 18.5: "1000 bodies at 60 fps" benchmark. Steps a seeded scene, records per-step times, and judges them
// against the 60 fps frame budget (16.67 ms) using the mean and the 95th percentile. Clock and step function are
// injectable so the judging logic is testable without depending on machine speed.
import { buildBenchWorld } from './bench_scenes.js';
import { stepWorld } from './world.js';

export const FRAME_BUDGET_MS = 1000 / 60;

/** Percentile (0..100) of a numeric array using linear interpolation. */
export function percentile(values, p) {
  if (!values.length) return 0;
  const s = [...values].sort((a, b) => a - b);
  const k = (Math.min(100, Math.max(0, p)) / 100) * (s.length - 1);
  const lo = Math.floor(k), hi = Math.ceil(k);
  return s[lo] + (s[hi] - s[lo]) * (k - lo);
}

/** Time `steps` steps of a scene; returns per-step durations plus summary stats and a pass flag. */
export function measureFps(name, count, { seed = 1, steps = 60, warmup = 5, dt = 1 / 60, budget = FRAME_BUDGET_MS, stepFn = stepWorld, now = () => performance.now() } = {}) {
  const w = buildBenchWorld(name, count, seed);
  for (let i = 0; i < warmup; i++) stepFn(w, dt);
  const times = [];
  for (let i = 0; i < steps; i++) {
    const t0 = now();
    stepFn(w, dt);
    times.push(now() - t0);
  }
  const mean = times.reduce((a, b) => a + b, 0) / (times.length || 1);
  const p95 = percentile(times, 95);
  const worst = times.length ? Math.max(...times) : 0;
  return { name, count, steps, mean, p95, worst, fps: mean > 0 ? 1000 / mean : Infinity, pass: p95 <= budget, budget };
}

/** Grow the body count (doubling, then bisecting) to find the largest count that still passes. */
export function findMaxBodies(name, { start = 125, limit = 4000, resolution = 25, ...opts } = {}) {
  const tried = [];
  const run = (n) => { const r = measureFps(name, n, opts); tried.push({ count: n, p95: r.p95, pass: r.pass }); return r.pass; };
  let lo = 0, hi = null, n = start;
  while (n <= limit) {
    if (run(n)) { lo = n; n *= 2; } else { hi = n; break; }
  }
  if (hi === null) return { max: lo, capped: true, tried };
  while (hi - lo > resolution) {
    const mid = Math.floor((lo + hi) / 2);
    if (run(mid)) lo = mid; else hi = mid;
  }
  return { max: lo, capped: false, tried };
}

/** Check the headline target: `target` bodies in the scene hold 60 fps. */
export const reachesTarget = (name, target = 1000, opts = {}) => measureFps(name, target, opts);

/** One-line report. */
export const fpsRow = (r) => `${r.name.padEnd(8)} n=${String(r.count).padStart(5)} mean=${r.mean.toFixed(2)}ms p95=${r.p95.toFixed(2)}ms ${r.pass ? 'PASS' : 'FAIL'} (${r.fps.toFixed(0)} fps)`;
