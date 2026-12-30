// Editor property panel 12.4: read and edit mass, friction, restitution and type of the selected bodies.
import { STATIC, DYNAMIC, KINEMATIC, setType, resetMassData } from './body.js';
import { getBody } from './world.js';

export const DEFAULT_FRICTION = 0.5;
export const DEFAULT_RESTITUTION = 0;
export const TYPES = [STATIC, DYNAMIC, KINEMATIC];
export const LIMITS = { friction: [0, 2], restitution: [0, 1], mass: [0.001, 1e6] };

const clamp = (v, [lo, hi]) => Math.min(hi, Math.max(lo, v));

/** Property values of one body (mass is the current computed mass; 0 for non-dynamic). */
export function readProps(body) {
  return {
    type: body.type,
    mass: body.mass,
    friction: body.friction ?? DEFAULT_FRICTION,
    restitution: body.restitution ?? DEFAULT_RESTITUTION,
  };
}

/** Panel rows for a selection: each field is the shared value, or `mixed: true` when bodies differ. */
export function panelFields(world, ids) {
  const bodies = ids.map((id) => getBody(world, id)).filter(Boolean);
  if (!bodies.length) return null;
  const props = bodies.map(readProps);
  const fields = {};
  for (const key of ['type', 'mass', 'friction', 'restitution']) {
    const first = props[0][key];
    const mixed = props.some((p) => Math.abs(p[key] === first ? 0 : 1) > 0 && (typeof first === 'number' ? Math.abs(p[key] - first) > 1e-9 : true));
    fields[key] = { value: mixed ? null : first, mixed, editable: key !== 'mass' || props.every((p) => p.type === DYNAMIC) };
  }
  fields.count = bodies.length;
  return fields;
}

/**
 * Apply one property edit to a body. Returns the previous value (for undo) or throws on bad input.
 * Mass edits scale every shape density so the shape layout stays and total mass equals `value`.
 */
export function setProp(body, key, value) {
  if (key === 'type') {
    if (!TYPES.includes(value)) throw new TypeError(`bad body type ${value}`);
    const old = body.type; setType(body, value); return old;
  }
  if (!Number.isFinite(value)) throw new TypeError(`${key} must be a finite number`);
  if (key === 'friction' || key === 'restitution') {
    const old = body[key] ?? (key === 'friction' ? DEFAULT_FRICTION : DEFAULT_RESTITUTION);
    body[key] = clamp(value, LIMITS[key]);
    return old;
  }
  if (key === 'mass') {
    if (body.type !== DYNAMIC) throw new Error('mass is only editable on dynamic bodies');
    const old = body.mass;
    const target = clamp(value, LIMITS.mass);
    if (old > 0 && body.shapes.length) {
      const k = target / old;
      for (const s of body.shapes) s.density *= k;
      resetMassData(body);
    }
    return old;
  }
  throw new Error(`unknown property ${key}`);
}

/** Apply an edit to every selected body; returns an undo record [{id, key, old}]. */
export function applyEdit(world, ids, key, value) {
  const record = [];
  for (const id of ids) {
    const b = getBody(world, id);
    if (!b) continue;
    if (key === 'mass' && b.type !== DYNAMIC) continue;
    record.push({ id, key, old: setProp(b, key, value) });
  }
  return record;
}

/** Revert an edit record produced by applyEdit. */
export function revertEdit(world, record) {
  for (const { id, key, old } of record) {
    const b = getBody(world, id);
    if (b) setProp(b, key, old);
  }
}
