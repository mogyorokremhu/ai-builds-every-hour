// Phase 18.1: benchmark scenes with fixed seeds. Each scene builder is deterministic for a given (name, count, seed),
// so timings and final-state hashes are comparable between runs, machines and optimisation experiments.
import { createWorld, addBody, stepWorld } from './world.js';
import { createBody } from './body.js';
import { circle, box } from './shapes.js';
import { mulberry32, range } from './rng.js';
import { addGround } from './scenes.js';
import { hashWorld, hex } from './state_hash.js';

/** Scene builders: (world, n, rng) => void. */
export const BENCH_SCENES = {
  /** Circles of varied radius dropped in a loose column. */
  rain(w, n, r) {
    for (let i = 0; i < n; i++)
      addBody(w, createBody({ position: { x: range(r, -10, 10), y: 2 + i * 0.4 }, shapes: [circle(range(r, 0.2, 0.5))] }));
  },
  /** A regular grid of small boxes with a random horizontal jitter. */
  grid(w, n, r) {
    const cols = Math.max(1, Math.ceil(Math.sqrt(n)));
    for (let i = 0; i < n; i++)
      addBody(w, createBody({ position: { x: (i % cols) * 1.1 + range(r, -0.05, 0.05), y: 1 + Math.floor(i / cols) * 1.1 }, shapes: [box(0.4)] }));
  },
  /** Mixed boxes and circles scattered in a wide area, with random initial velocities. */
  scatter(w, n, r) {
    for (let i = 0; i < n; i++) {
      const b = createBody({ position: { x: range(r, -20, 20), y: range(r, 1, 30) }, shapes: [i % 2 ? box(range(r, 0.2, 0.5)) : circle(range(r, 0.2, 0.5))] });
      b.v.x = range(r, -3, 3);
      b.v.y = range(r, -3, 3);
      addBody(w, b);
    }
  },
};

/** Build a ready-to-step benchmark world; the same arguments always give the same world. */
export function buildBenchWorld(name, count = 100, seed = 1) {
  const build = BENCH_SCENES[name];
  if (!build) throw new Error('unknown bench scene: ' + name);
  const w = createWorld();
  addGround(w, 0);
  build(w, count, mulberry32(seed));
  return w;
}

/** Run a scene for `steps` and report { name, count, seed, steps, ms, stepsPerSec, hash } (hash is the final-state hash). */
export function runBench(name, { count = 100, seed = 1, steps = 120, dt = 1 / 60, stepFn = stepWorld, now = () => performance.now() } = {}) {
  const w = buildBenchWorld(name, count, seed);
  const t0 = now();
  for (let i = 0; i < steps; i++) stepFn(w, dt);
  const ms = now() - t0;
  return { name, count, seed, steps, ms, stepsPerSec: ms > 0 ? steps / (ms / 1000) : Infinity, hash: hex(hashWorld(w)) };
}

/** Run every scene once; returns the result list. */
export const runAllBenches = (opts = {}) => Object.keys(BENCH_SCENES).map((n) => runBench(n, opts));

/** One-line table rows for display. */
export const benchRows = (results) => results.map((r) => `${r.name.padEnd(8)} n=${String(r.count).padStart(5)} ${r.ms.toFixed(1).padStart(8)}ms hash=${r.hash}`);
