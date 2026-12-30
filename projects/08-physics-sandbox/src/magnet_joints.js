// Magnet joints: bodies carrying a `magnet` tag attract (opposite poles) or repel (equal poles) each other
// through pole points fixed in body space. Force follows 1/r^2 (softened), is capped, and a pair "snaps"
// (latches) when poles come within snapDistance; a latched pair holds with a spring until pulled past breakForce.
import { DYNAMIC, applyForce } from './body.js';
import { apply } from './transform.js';

/** Create an empty magnet system. */
export const createMagnets = () => ({ latched: new Map(), nextId: 1 });

/**
 * Tag a body as a magnet. o: { pole: {x,y} local point (default 0,0), polarity: +1 | -1, strength (default 20),
 * group (only equal groups interact; default 'default'), snapDistance (default 0.3), breakForce (default 60) }.
 */
export function tagMagnet(b, o = {}) {
  const polarity = o.polarity ?? 1;
  if (polarity !== 1 && polarity !== -1) throw new RangeError('polarity must be +1 or -1');
  b.magnet = {
    pole: { x: o.pole?.x ?? 0, y: o.pole?.y ?? 0 }, polarity, strength: o.strength ?? 20,
    group: o.group ?? 'default', snapDistance: o.snapDistance ?? 0.3, breakForce: o.breakForce ?? 60,
  };
  return b;
}

/** Remove the magnet tag. */
export const untagMagnet = (b) => { delete b.magnet; };

/** World position of a magnet's pole. */
export const polePosition = (b) => apply(b.xf, b.magnet.pole);

const MAX_FORCE = 500;
const SOFT = 0.15;
const key = (a, b) => (a.uid < b.uid ? `${a.uid}:${b.uid}` : `${b.uid}:${a.uid}`);

/** Signed pair force magnitude at distance d: positive = attraction. Equal poles repel, opposite attract. */
export function pairMagnitude(ma, mb, d) {
  const r = Math.max(d, SOFT);
  const mag = (ma.strength * mb.strength) / (r * r) / 20;
  return Math.min(mag, MAX_FORCE) * (ma.polarity === mb.polarity ? -1 : 1);
}

/** True if the two bodies can interact (both tagged, same group, at least one dynamic). */
export const canInteract = (a, b) => a !== b && !!a.magnet && !!b.magnet && a.magnet.group === b.magnet.group
  && (a.type === DYNAMIC || b.type === DYNAMIC);

/**
 * Apply magnet forces for one step. Pairs of opposite poles closer than snapDistance latch and are held by a
 * spring toward coincident poles; a latch releases once the spring force exceeds the weaker breakForce.
 * Returns { forces, latched, broken } counts.
 */
export function applyMagnets(bodies, sys, k = 400) {
  const mags = bodies.filter((b) => b.magnet);
  let forces = 0, broken = 0;
  for (let i = 0; i < mags.length; i++) {
    for (let j = i + 1; j < mags.length; j++) {
      const a = mags[i], b = mags[j];
      if (!canInteract(a, b)) continue;
      const pa = polePosition(a), pb = polePosition(b);
      const dx = pb.x - pa.x, dy = pb.y - pa.y;
      const d = Math.hypot(dx, dy);
      const id = key(a, b);
      const opposite = a.magnet.polarity !== b.magnet.polarity;
      if (sys.latched.has(id)) {
        const f = k * d;
        if (f > Math.min(a.magnet.breakForce, b.magnet.breakForce)) { sys.latched.delete(id); broken++; continue; }
        if (d > 0) { const fx = (dx / d) * f, fy = (dy / d) * f; applyForce(a, { x: fx, y: fy }, pa); applyForce(b, { x: -fx, y: -fy }, pb); forces++; }
        continue;
      }
      if (opposite && d <= Math.min(a.magnet.snapDistance, b.magnet.snapDistance)) { sys.latched.set(id, [a.uid, b.uid]); continue; }
      if (d === 0) continue;
      const m = pairMagnitude(a.magnet, b.magnet, d);
      const fx = (dx / d) * m, fy = (dy / d) * m;
      applyForce(a, { x: fx, y: fy }, pa);
      applyForce(b, { x: -fx, y: -fy }, pb);
      forces++;
    }
  }
  return { forces, latched: sys.latched.size, broken };
}

/** Is this pair currently latched? */
export const isLatched = (sys, a, b) => sys.latched.has(key(a, b));

/** Force release of every latch involving body b (e.g. when it is deleted). Returns how many were freed. */
export function releaseBody(sys, b) {
  let n = 0;
  for (const [id, uids] of sys.latched) if (uids.includes(b.uid)) { sys.latched.delete(id); n++; }
  return n;
}

/** JSON for one tagged body's magnet (null when untagged). */
export const magnetToJSON = (b) => (b.magnet ? { ...b.magnet, pole: { ...b.magnet.pole } } : null);
export const magnetFromJSON = (b, j) => (j ? tagMagnet(b, j) : b);
