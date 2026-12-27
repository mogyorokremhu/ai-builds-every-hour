// Brute-force broadphase: O(n^2) reference implementation used to cross-check faster ones.
import { union, overlaps } from './aabb.js';
import { computeAABB } from './shapes.js';
import { DYNAMIC } from './body.js';

/** World-space AABB of a whole body (union of all its shapes), or null if it has none. */
export function bodyAABB(body) {
  let box = null;
  for (const { shape } of body.shapes) {
    const b = computeAABB(shape, body.xf);
    box = box ? union(box, b) : b;
  }
  return box;
}

/** Two bodies may collide unless both are non-dynamic (static/kinematic never pair with each other). */
export const canPair = (a, b) => a !== b && (a.type === DYNAMIC || b.type === DYNAMIC);

/**
 * Find every overlapping body pair. Returns [[idA, idB], ...] with idA < idB, sorted
 * lexicographically so results can be compared directly with other broadphases.
 * `boxOf` lets callers substitute fattened boxes (default: tight body AABB).
 */
export function findPairsBrute(bodies, boxOf = bodyAABB) {
  const boxes = bodies.map((b) => boxOf(b));
  const pairs = [];
  for (let i = 0; i < bodies.length; i++) {
    if (!boxes[i]) continue;
    for (let j = i + 1; j < bodies.length; j++) {
      if (!boxes[j] || !canPair(bodies[i], bodies[j])) continue;
      if (overlaps(boxes[i], boxes[j])) {
        const a = bodies[i].id, b = bodies[j].id;
        pairs.push(a < b ? [a, b] : [b, a]);
      }
    }
  }
  return pairs.sort((p, q) => p[0] - q[0] || p[1] - q[1]);
}

/** Convenience: pairs for a world. */
export const worldPairsBrute = (world, boxOf) => findPairsBrute(world.bodies, boxOf);
