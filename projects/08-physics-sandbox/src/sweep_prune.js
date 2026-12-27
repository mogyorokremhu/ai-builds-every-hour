// Sweep-and-prune broadphase on the x axis. Sorts boxes by min.x, then sweeps left to right
// keeping an "active" list of boxes whose x-interval still covers the sweep position.
// Results match findPairsBrute exactly (same box source, same pair filtering).
import { overlaps } from './aabb.js';
import { bodyAABB, canPair } from './broadphase_brute.js';

/** Persistent sorted endpoint list; insertion sort is near-linear when order barely changes (coherence). */
export function createSweep() {
  return { items: [], swaps: 0 };
}

/** Rebuild the item list from bodies, reusing the previous order so insertion sort stays cheap. */
export function updateSweep(sweep, bodies, boxOf = bodyAABB) {
  const prev = new Map(sweep.items.map((it, i) => [it.body.id, i]));
  const items = [];
  for (const body of bodies) {
    const box = boxOf(body);
    if (box) items.push({ body, box, rank: prev.has(body.id) ? prev.get(body.id) : Infinity });
  }
  items.sort((a, b) => a.rank - b.rank);
  // insertion sort by min.x (stable, cheap for nearly sorted input)
  for (let i = 1; i < items.length; i++) {
    const cur = items[i];
    let j = i - 1;
    while (j >= 0 && items[j].box.min.x > cur.box.min.x) { items[j + 1] = items[j]; j--; sweep.swaps++; }
    items[j + 1] = cur;
  }
  sweep.items = items;
  return sweep;
}

/** Sweep the sorted items and return sorted [idA, idB] pairs (idA < idB). */
export function sweepPairs(sweep) {
  const pairs = [];
  let active = [];
  for (const it of sweep.items) {
    active = active.filter((o) => o.box.max.x >= it.box.min.x);
    for (const o of active) {
      if (canPair(o.body, it.body) && overlaps(o.box, it.box)) {
        const a = o.body.id, b = it.body.id;
        pairs.push(a < b ? [a, b] : [b, a]);
      }
    }
    active.push(it);
  }
  return pairs.sort((p, q) => p[0] - q[0] || p[1] - q[1]);
}

/** One-shot convenience: pairs for a list of bodies. */
export function findPairsSweep(bodies, boxOf = bodyAABB) {
  return sweepPairs(updateSweep(createSweep(), bodies, boxOf));
}

export const worldPairsSweep = (world, boxOf) => findPairsSweep(world.bodies, boxOf);
