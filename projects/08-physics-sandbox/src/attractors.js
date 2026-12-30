// Radial attractors and repulsors: point sources that pull (strength > 0) or push (strength < 0) bodies.
// Falloff modes: 'inverse' (1/r), 'inverse2' (1/r^2, gravity-like), 'linear' (spring-like, fades to 0 at radius),
// 'constant'. Force is scaled by body mass when mode mass=true so acceleration is independent of mass.
import { DYNAMIC, worldCenter, applyForce } from './body.js';

const FALLOFFS = ['inverse', 'inverse2', 'linear', 'constant'];

/** Create an empty set of radial sources. */
export const createAttractors = () => ({ sources: [], nextId: 1 });

/**
 * Add a source. o: { x, y, strength (N or m/s^2 at 1 m; negative repels), radius (cutoff, default Infinity),
 * softening (min distance, default 0.25), falloff, byMass (default true), enabled }. Returns its id.
 */
export function addAttractor(set, o) {
  const falloff = o.falloff ?? 'inverse2';
  if (!FALLOFFS.includes(falloff)) throw new TypeError(`bad falloff ${falloff}`);
  const radius = o.radius ?? Infinity;
  if (!(radius > 0)) throw new RangeError('radius must be > 0');
  const s = {
    id: set.nextId++, x: o.x, y: o.y, strength: o.strength ?? 10, radius,
    softening: o.softening ?? 0.25, falloff, byMass: o.byMass ?? true, enabled: o.enabled ?? true,
  };
  set.sources.push(s);
  return s.id;
}

/** Remove a source by id; returns true if it existed. */
export function removeAttractor(set, id) {
  const i = set.sources.findIndex((s) => s.id === id);
  if (i < 0) return false;
  set.sources.splice(i, 1);
  return true;
}

/** Magnitude of the pull at distance d (signed by strength; positive = toward the source). */
export function falloffMagnitude(s, d) {
  if (d >= s.radius) return 0;
  const r = Math.max(d, s.softening);
  switch (s.falloff) {
    case 'inverse': return s.strength / r;
    case 'inverse2': return s.strength / (r * r);
    case 'linear': return Number.isFinite(s.radius) ? s.strength * (1 - d / s.radius) : s.strength;
    default: return s.strength;
  }
}

/** Force vector one source exerts at point p on a body of mass m (toward the source when positive). */
export function sourceForce(s, p, m = 1) {
  if (!s.enabled) return { x: 0, y: 0 };
  const dx = s.x - p.x, dy = s.y - p.y;
  const d = Math.hypot(dx, dy);
  if (d === 0) return { x: 0, y: 0 };
  const mag = falloffMagnitude(s, d) * (s.byMass ? m : 1);
  return { x: (dx / d) * mag, y: (dy / d) * mag };
}

/** Net force of all sources at p. */
export function fieldAt(set, p, m = 1) {
  let x = 0, y = 0;
  for (const s of set.sources) { const f = sourceForce(s, p, m); x += f.x; y += f.y; }
  return { x, y };
}

/** Apply all sources to dynamic bodies (b.ignoreAttractors skips one). Returns the number of bodies pushed. */
export function applyAttractors(bodies, set) {
  let n = 0;
  for (const b of bodies) {
    if (b.type !== DYNAMIC || b.ignoreAttractors) continue;
    const f = fieldAt(set, worldCenter(b), b.mass || 1);
    if (f.x === 0 && f.y === 0) continue;
    applyForce(b, f);
    n++;
  }
  return n;
}

/** Orbital speed for a circular orbit of radius r around an inverse-square source (acceleration form). */
export const circularOrbitSpeed = (s, r) => Math.sqrt(Math.abs(falloffMagnitude(s, r)) * r);

/** Escape speed from distance r in an inverse-square field: sqrt(2*k/r) where k = strength. */
export const escapeSpeed = (s, r) => Math.sqrt((2 * Math.abs(s.strength)) / Math.max(r, s.softening));

/** Ring samples for drawing each source's radius of influence (finite radii only). */
export function attractorRings(set, segments = 48) {
  return set.sources.filter((s) => Number.isFinite(s.radius)).map((s) => ({
    id: s.id, repel: s.strength < 0,
    points: Array.from({ length: segments }, (_, i) => {
      const a = (2 * Math.PI * i) / segments;
      return { x: s.x + s.radius * Math.cos(a), y: s.y + s.radius * Math.sin(a) };
    }),
  }));
}

/** JSON round-trip for scene files (Infinity radius stored as null). */
export const attractorsToJSON = (set) => set.sources.map((s) => ({ ...s, radius: Number.isFinite(s.radius) ? s.radius : null }));
export function attractorsFromJSON(list) {
  const set = createAttractors();
  for (const o of list ?? []) addAttractor(set, { ...o, radius: o.radius ?? Infinity });
  return set;
}
