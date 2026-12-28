// Island statistics 6.6: numbers for the debug panel (island count, size histogram, sleeping share).
import { STATIC } from './body.js';

/** Summary of one island: body/contact counts, sleeping state and the smallest sleep timer. */
export function describeIsland(island) {
  const n = island.bodies.length;
  const asleep = island.bodies.filter((b) => b.awake === false).length;
  let minTimer = Infinity;
  for (const b of island.bodies) minTimer = Math.min(minTimer, b.sleepTime ?? 0);
  return {
    bodies: n,
    contacts: island.contacts.length,
    asleep,
    sleeping: n > 0 && asleep === n,
    minTimer: n > 0 ? minTimer : 0,
  };
}

/** Histogram of island sizes: Map(bodyCount -> numberOfIslands), sorted by size. */
export function sizeHistogram(islands) {
  const h = new Map();
  for (const isl of islands) h.set(isl.bodies.length, (h.get(isl.bodies.length) ?? 0) + 1);
  return new Map([...h.entries()].sort((a, b) => a[0] - b[0]));
}

/** Aggregate statistics over all islands plus the world's bodies (to count statics and loners). */
export function islandStats(islands, bodies = []) {
  const infos = islands.map(describeIsland);
  const total = infos.length;
  const sleepingIslands = infos.filter((i) => i.sleeping).length;
  const dynBodies = infos.reduce((s, i) => s + i.bodies, 0);
  const sleepingBodies = infos.reduce((s, i) => s + i.asleep, 0);
  const largest = infos.reduce((m, i) => Math.max(m, i.bodies), 0);
  const staticCount = bodies.filter((b) => b.type === STATIC).length;
  return {
    islands: total,
    sleepingIslands,
    awakeIslands: total - sleepingIslands,
    dynamicBodies: dynBodies,
    sleepingBodies,
    staticBodies: staticCount,
    largest,
    average: total ? dynBodies / total : 0,
    singletons: infos.filter((i) => i.bodies === 1).length,
    sleepingShare: dynBodies ? sleepingBodies / dynBodies : 0,
    histogram: sizeHistogram(islands),
  };
}

/** Text lines for the debug panel. */
export function formatIslandStats(s) {
  const hist = [...s.histogram.entries()].map(([k, v]) => `${k}x${v}`).join(' ') || '-';
  return [
    `islands: ${s.islands} (${s.awakeIslands} awake, ${s.sleepingIslands} asleep)`,
    `bodies: ${s.dynamicBodies} dynamic (${(s.sleepingShare * 100).toFixed(0)}% asleep), ${s.staticBodies} static`,
    `largest: ${s.largest}  average: ${s.average.toFixed(2)}  singletons: ${s.singletons}`,
    `sizes: ${hist}`,
  ];
}
