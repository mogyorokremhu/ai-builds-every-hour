// Broadphase benchmark + unified adapters so every broadphase can be cross-checked
// against the brute-force reference and timed on the same scenes.
import { findPairsBrute, bodyAABB, canPair } from './broadphase_brute.js';
import { findPairsSweep } from './sweep_prune.js';
import { findPairsGrid, suggestCellSize } from './spatial_hash.js';
import { createTree, createProxy, query } from './aabb_tree.js';
import { createBody, STATIC } from './body.js';
import { circle } from './shapes.js';
import { mulberry32 } from './rng.js';

/** Pairs via a dynamic AABB tree (tight boxes only, margin 0 so results match brute force). */
export function findPairsTree(bodies, boxOf = bodyAABB) {
  const t = createTree(0), ids = new Map();
  for (const b of bodies) {
    const box = boxOf(b);
    if (box) ids.set(createProxy(t, box, b), b);
  }
  const out = [];
  for (const [id, a] of ids) {
    query(t, boxOf(a), (other, b) => {
      if (other > id && canPair(a, b)) out.push(a.id < b.id ? [a.id, b.id] : [b.id, a.id]);
    });
  }
  return out.sort((p, q) => p[0] - q[0] || p[1] - q[1]);
}

/** Name -> (bodies) => sorted pair list. */
export const BROADPHASES = {
  brute: (bodies) => findPairsBrute(bodies),
  sweep: (bodies) => findPairsSweep(bodies),
  grid: (bodies) => findPairsGrid(bodies, suggestCellSize(bodies)),
  tree: (bodies) => findPairsTree(bodies),
};

/** Deterministic scene: n circles scattered over a square, every 9th one static. */
export function makeScene(n, seed = 1, density = 0.15) {
  const r = mulberry32(seed), size = Math.sqrt(n / density);
  const bodies = [];
  for (let i = 0; i < n; i++) {
    const b = createBody({
      position: { x: r() * size, y: r() * size },
      shapes: [circle(0.3 + r() * 0.5)],
      type: i % 9 === 0 ? STATIC : undefined,
    });
    b.id = i + 1; // unique ids (bodies outside a world have none)
    bodies.push(b);
  }
  return bodies;
}

const key = (p) => p[0] + ':' + p[1];

/** Compare two pair lists; returns { equal, missing, extra } relative to `expected`. */
export function diffPairs(expected, actual) {
  const e = new Set(expected.map(key)), a = new Set(actual.map(key));
  const missing = [...e].filter((k) => !a.has(k)), extra = [...a].filter((k) => !e.has(k));
  return { equal: !missing.length && !extra.length, missing, extra };
}

/** Time each broadphase on a scene (best of `reps`, ms) and verify against brute force. */
export function benchmark(n, { seed = 1, reps = 3, now = () => performance.now() } = {}) {
  const bodies = makeScene(n, seed), ref = BROADPHASES.brute(bodies), rows = [];
  for (const [name, fn] of Object.entries(BROADPHASES)) {
    let best = Infinity, pairs = [];
    for (let i = 0; i < reps; i++) {
      const t0 = now();
      pairs = fn(bodies);
      best = Math.min(best, now() - t0);
    }
    rows.push({ name, n, ms: best, pairs: pairs.length, correct: diffPairs(ref, pairs).equal });
  }
  return rows;
}

/** Plain-text table of benchmark rows. */
export function formatBench(rows) {
  const head = 'name    n      ms       pairs  ok';
  return [head, ...rows.map((r) => `${r.name.padEnd(7)} ${String(r.n).padEnd(6)} ${r.ms.toFixed(3).padStart(8)} ${String(r.pairs).padStart(6)}  ${r.correct ? 'yes' : 'NO'}`)].join('\n');
}

if (import.meta.url === `file://${process.argv[1]}`) {
  for (const n of [100, 400, 1600]) console.log(formatBench(benchmark(n)) + '\n');
}
