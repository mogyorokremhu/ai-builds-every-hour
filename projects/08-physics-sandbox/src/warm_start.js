// Warm starting 5.6: reuse last frame's accumulated impulses so the solver starts near the answer.
// Points are matched by feature id (see contact_id.js); matched impulses are scaled and re-applied.
import { applyPairImpulse } from './normal_solver.js';

export const DEFAULT_WARM_FACTOR = 0.9; // < 1 damps stale impulses so they cannot over-push

/** Key for a body pair, independent of order. Bodies need a numeric `id`. */
export function pairKey(a, b) {
  return a.id < b.id ? `${a.id}:${b.id}` : `${b.id}:${a.id}`;
}

/** Snapshot impulses of solved contacts: Map<pairKey, Map<pointId, {n, t}>>. */
export function cacheImpulses(contacts) {
  const cache = new Map();
  for (const c of contacts) {
    const key = pairKey(c.bodyA, c.bodyB);
    let m = cache.get(key);
    if (!m) cache.set(key, (m = new Map()));
    for (const p of c.points) {
      if (p.id !== undefined) m.set(p.id, { n: p.normalImpulse, t: p.tangentImpulse, flip: c.bodyA.id > c.bodyB.id });
    }
  }
  return cache;
}

/**
 * Copy cached impulses onto fresh contacts (matched by pair + point id), scaled by `factor`.
 * Tangent impulse changes sign if the pair's A/B order flipped. Unmatched points stay at 0.
 * @returns {{matched:number, fresh:number}}
 */
export function loadImpulses(contacts, cache, factor = DEFAULT_WARM_FACTOR) {
  let matched = 0, fresh = 0;
  for (const c of contacts) {
    const m = cache.get(pairKey(c.bodyA, c.bodyB));
    const flip = c.bodyA.id > c.bodyB.id;
    for (const p of c.points) {
      const o = m && p.id !== undefined ? m.get(p.id) : undefined;
      if (o) {
        const sign = o.flip === flip ? 1 : -1;
        p.normalImpulse = o.n * factor;
        p.tangentImpulse = o.t * factor * sign;
        matched++;
      } else {
        p.normalImpulse = 0;
        p.tangentImpulse = 0;
        fresh++;
      }
    }
  }
  return { matched, fresh };
}

/** Apply each point's stored impulses to the body velocities (call once before the iterations). */
export function applyWarmStart(contacts) {
  for (const c of contacts) {
    const { normal: n, tangent: t } = c;
    for (const p of c.points) {
      if (!p.normalImpulse && !p.tangentImpulse) continue;
      applyPairImpulse(c.bodyA, c.bodyB, p.rA, p.rB, {
        x: n.x * p.normalImpulse + t.x * p.tangentImpulse,
        y: n.y * p.normalImpulse + t.y * p.tangentImpulse,
      });
    }
  }
}
