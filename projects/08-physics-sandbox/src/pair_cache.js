// Persistent pair cache: diffs each frame's broadphase pairs against the previous frame
// and reports begin / persist / end events, like a contact manager would consume.

const keyOf = (a, b) => (a < b ? `${a}:${b}` : `${b}:${a}`);

/** Create an empty cache. `age` counts consecutive frames a pair has been alive. */
export function createPairCache() {
  return { pairs: new Map(), frame: 0 };
}

/**
 * Feed this frame's pairs ([idA, idB] arrays). Returns {begin, persist, end} arrays of
 * [idA, idB] (sorted ids). Pairs not seen this frame are dropped and reported in `end`.
 */
export function updatePairs(cache, pairs) {
  cache.frame++;
  const begin = [], persist = [], end = [];
  const seen = new Set();
  for (const [x, y] of pairs) {
    const a = Math.min(x, y), b = Math.max(x, y), k = keyOf(a, b);
    if (seen.has(k)) continue;
    seen.add(k);
    const prev = cache.pairs.get(k);
    if (prev) {
      prev.age++;
      prev.last = cache.frame;
      persist.push([a, b]);
    } else {
      cache.pairs.set(k, { a, b, age: 1, born: cache.frame, last: cache.frame });
      begin.push([a, b]);
    }
  }
  for (const [k, p] of cache.pairs) {
    if (p.last !== cache.frame) {
      end.push([p.a, p.b]);
      cache.pairs.delete(k);
    }
  }
  const order = (p, q) => p[0] - q[0] || p[1] - q[1];
  return { begin: begin.sort(order), persist: persist.sort(order), end: end.sort(order) };
}

/** Age (frames alive) of a pair, or 0 if it is not in the cache. */
export function pairAge(cache, a, b) {
  const p = cache.pairs.get(keyOf(a, b));
  return p ? p.age : 0;
}

/** Remove every pair involving a body (call when a body is destroyed). Returns the ended pairs. */
export function removeBodyPairs(cache, id) {
  const ended = [];
  for (const [k, p] of cache.pairs) {
    if (p.a === id || p.b === id) {
      ended.push([p.a, p.b]);
      cache.pairs.delete(k);
    }
  }
  return ended.sort((p, q) => p[0] - q[0] || p[1] - q[1]);
}

/** Number of live pairs. */
export const pairCount = (cache) => cache.pairs.size;

/** Subscribe-style helper: calls handlers.begin/persist/end(a, b, age) for each event. */
export function dispatchPairEvents(cache, events, handlers) {
  for (const [a, b] of events.begin) handlers.begin?.(a, b, 1);
  for (const [a, b] of events.persist) handlers.persist?.(a, b, pairAge(cache, a, b));
  for (const [a, b] of events.end) handlers.end?.(a, b, 0);
}
