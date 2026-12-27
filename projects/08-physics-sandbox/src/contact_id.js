// Narrowphase 4.5: contact feature ids so contacts can be matched across frames (warm starting).
// An id packs four small integers like Box2D's b2ContactID: (referenceEdge, incidentEdge, type, end).
import { collidePolygons } from './clip.js';

export const FEATURE = Object.freeze({ VERTEX: 0, FACE: 1, CIRCLE: 2 });

/** Pack feature info into one 32-bit-safe integer (each field 0-255, in 4 bytes). */
export function packId(refEdge, incEdge, type, end = 0) {
  return ((refEdge & 255) << 24 | (incEdge & 255) << 16 | (type & 255) << 8 | (end & 255)) >>> 0;
}

/** Inverse of packId. */
export function unpackId(id) {
  return { refEdge: (id >>> 24) & 255, incEdge: (id >>> 16) & 255, type: (id >>> 8) & 255, end: id & 255 };
}

/** Swap which body is "A": reference/incident roles stay but the id gets a flipped bit-pattern. */
export function flipId(id) {
  const u = unpackId(id);
  return packId(u.incEdge, u.refEdge, u.type, u.end);
}

/**
 * Collide two polygons and stamp each contact point with a stable feature id.
 * The id depends only on which edges and which clipped end produced the point, so it survives small motion.
 * @returns {null | {normal, points: Array<{point, separation, id}>, reference, referenceEdge, incidentEdge}}
 */
export function collideWithIds(vertsA, vertsB, margin = 0) {
  const m = collidePolygons(vertsA, vertsB, margin);
  if (!m) return null;
  const flip = m.reference === 'B' ? 1 : 0;
  const points = m.points.map((p, k) => ({
    point: p.point,
    separation: p.separation,
    // end is keyed by clip order; the flip bit keeps A-reference and B-reference ids distinct
    id: packId(m.referenceEdge, m.incidentEdge, FEATURE.FACE, k | (flip << 1)),
  }));
  return { ...m, points };
}

/**
 * Match new contact points against the previous frame by id.
 * Copies accumulated impulses (normalImpulse/tangentImpulse) from matches; unmatched points start at 0.
 * @param {Array} oldPoints previous points with {id, normalImpulse, tangentImpulse}
 * @param {Array} newPoints fresh points with {id}
 * @returns {{points: Array, matched: number, lost: number}}
 */
export function matchContacts(oldPoints, newPoints) {
  const byId = new Map();
  for (const o of oldPoints) byId.set(o.id, o);
  let matched = 0;
  const points = newPoints.map((n) => {
    const o = byId.get(n.id);
    if (o) {
      matched++;
      byId.delete(n.id);
      return { ...n, normalImpulse: o.normalImpulse || 0, tangentImpulse: o.tangentImpulse || 0, persisted: true };
    }
    return { ...n, normalImpulse: 0, tangentImpulse: 0, persisted: false };
  });
  return { points, matched, lost: byId.size };
}
