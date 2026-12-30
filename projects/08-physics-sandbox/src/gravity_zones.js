// Gravity zones and a global gravity direction.
// A field = { gravity: {x,y}, zones: [...] }. Zones are rectangles or circles that either
// replace the global gravity inside them ('set') or add to it ('add').
import { DYNAMIC, worldCenter } from './body.js';
import { integrateVelocity, integratePosition } from './integrator.js';

/** Global gravity from a strength and a direction in degrees (0 = right, 90 = down, y grows downward). */
export function gravityFromAngle(strength, degrees) {
  const r = (degrees * Math.PI) / 180;
  return { x: strength * Math.cos(r), y: strength * Math.sin(r) };
}

/** Create an empty field with the given global gravity. */
export function createField(gravity = { x: 0, y: 9.81 }) {
  return { gravity: { ...gravity }, zones: [], nextId: 1 };
}

/** Add a zone. opts: { shape:'rect'|'circle', x, y, w, h | r, gravity:{x,y}, mode:'set'|'add' }. Returns its id. */
export function addZone(field, opts) {
  const shape = opts.shape ?? 'rect';
  if (shape !== 'rect' && shape !== 'circle') throw new TypeError(`bad zone shape ${shape}`);
  const mode = opts.mode ?? 'set';
  if (mode !== 'set' && mode !== 'add') throw new TypeError(`bad zone mode ${mode}`);
  const z = { id: field.nextId++, shape, mode, x: opts.x, y: opts.y, gravity: { ...opts.gravity } };
  if (shape === 'rect') { z.w = opts.w; z.h = opts.h; if (!(z.w > 0 && z.h > 0)) throw new RangeError('rect zone needs w,h > 0'); }
  else { z.r = opts.r; if (!(z.r > 0)) throw new RangeError('circle zone needs r > 0'); }
  field.zones.push(z);
  return z.id;
}

/** Remove a zone by id; returns true if it existed. */
export function removeZone(field, id) {
  const i = field.zones.findIndex((z) => z.id === id);
  if (i < 0) return false;
  field.zones.splice(i, 1);
  return true;
}

/** True when point p lies inside zone z (rect is centred on x,y). */
export function inZone(z, p) {
  if (z.shape === 'circle') return (p.x - z.x) ** 2 + (p.y - z.y) ** 2 <= z.r * z.r;
  return Math.abs(p.x - z.x) <= z.w / 2 && Math.abs(p.y - z.y) <= z.h / 2;
}

/** Effective gravity at a point: latest 'set' zone wins, then all 'add' zones are summed on top. */
export function gravityAt(field, p) {
  let g = field.gravity;
  const adds = [];
  for (const z of field.zones) {
    if (!inZone(z, p)) continue;
    if (z.mode === 'set') g = z.gravity; else adds.push(z.gravity);
  }
  let x = g.x, y = g.y;
  for (const a of adds) { x += a.x; y += a.y; }
  return { x, y };
}

/** Step one body using the gravity at its centre of mass. */
export function stepInField(b, dt, field) {
  if (b.type === DYNAMIC) integrateVelocity(b, dt, gravityAt(field, worldCenter(b)));
  integratePosition(b, dt);
  b.force.x = 0; b.force.y = 0; b.torque = 0;
  return b;
}

/** Step many bodies. */
export function stepAllInField(bodies, dt, field) {
  for (const b of bodies) stepInField(b, dt, field);
  return bodies;
}

/** Serialize / restore a field (for scene files). */
export const fieldToJSON = (f) => ({ gravity: { ...f.gravity }, zones: f.zones.map((z) => ({ ...z, gravity: { ...z.gravity } })) });
export function fieldFromJSON(j) {
  const f = createField(j.gravity);
  for (const z of j.zones ?? []) addZone(f, z);
  return f;
}
