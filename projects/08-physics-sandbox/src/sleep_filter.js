// Sleeping 6.5: sleep-aware broadphase skipping.
// Pairs where nothing can move (sleeping/static vs sleeping/static) are dropped before the narrowphase,
// and sleeping bodies' proxies are not re-fattened or moved in the broadphase.
import { STATIC } from './body.js';

/** A body is "inert" when it can't generate motion this step: static, or dynamic and asleep. */
export function isInert(b) {
  return b.type === STATIC || b.awake === false;
}

/** True when a pair needs no narrowphase work (both bodies inert). */
export function canSkipPair(a, b) {
  return isInert(a) && isInert(b);
}

/**
 * Filter broadphase pairs ([idA, idB]) using a lookup of id -> body.
 * Pairs with a missing body are kept (let later stages complain).
 * @returns {{pairs:number[][], skipped:number}}
 */
export function filterSleepingPairs(pairs, byId) {
  const get = typeof byId === 'function' ? byId : (id) => byId.get(id);
  const out = [];
  let skipped = 0;
  for (const p of pairs) {
    const a = get(p[0]), b = get(p[1]);
    if (a && b && canSkipPair(a, b)) skipped++;
    else out.push(p);
  }
  return { pairs: out, skipped };
}

/** Bodies whose broadphase proxy must be refreshed this step (awake, non-static). */
export function proxiesToUpdate(bodies) {
  return bodies.filter((b) => b.type !== STATIC && b.awake !== false);
}

/** Fraction of pairs skipped, for the debug panel (0 when there were none). */
export function skipRatio(total, skipped) {
  return total > 0 ? skipped / total : 0;
}
