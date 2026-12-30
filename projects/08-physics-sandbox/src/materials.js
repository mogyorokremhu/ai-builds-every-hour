// Material presets 13.1: named density/friction/restitution bundles for bodies.
import { resetMassData } from './body.js';

/** Preset table. density in kg/m^2 (2D), friction and restitution are unitless. */
export const MATERIALS = Object.freeze({
  rubber: { density: 1.1, friction: 1.2, restitution: 0.85, color: '#2b2b33' },
  wood: { density: 0.6, friction: 0.5, restitution: 0.25, color: '#b07a45' },
  ice: { density: 0.9, friction: 0.03, restitution: 0.05, color: '#bfe8ff' },
  steel: { density: 7.8, friction: 0.45, restitution: 0.15, color: '#9aa3ad' },
  wool: { density: 0.15, friction: 0.9, restitution: 0.0, color: '#e8d9c4' },
});

export const MATERIAL_NAMES = Object.freeze(Object.keys(MATERIALS));

/** Look up a preset (case-insensitive); throws on unknown names. */
export function getMaterial(name) {
  const m = MATERIALS[String(name).toLowerCase()];
  if (!m) throw new RangeError(`unknown material "${name}"; try ${MATERIAL_NAMES.join(', ')}`);
  return m;
}

/** Apply a preset to a body: sets friction, restitution, shape densities, tag and recomputes mass. */
export function applyMaterial(body, name) {
  const m = getMaterial(name);
  body.friction = m.friction;
  body.restitution = m.restitution;
  body.material = String(name).toLowerCase();
  for (const s of body.shapes) s.density = m.density;
  resetMassData(body);
  return body;
}

/** Name of the preset whose properties match the body exactly, or null for a custom mix. */
export function detectMaterial(body) {
  if (body.material && MATERIALS[body.material]) {
    const m = MATERIALS[body.material];
    if (body.friction === m.friction && body.restitution === m.restitution) return body.material;
  }
  return null;
}

/** Preset whose (friction, restitution) is nearest to the given values. */
export function nearestMaterial(friction, restitution) {
  let best = null, bestD = Infinity;
  for (const n of MATERIAL_NAMES) {
    const m = MATERIALS[n];
    const d = (m.friction - friction) ** 2 + (m.restitution - restitution) ** 2;
    if (d < bestD) { bestD = d; best = n; }
  }
  return best;
}

/** Undoable-friendly command that swaps a body's material and restores the old values. */
export function materialCommand(body, name) {
  getMaterial(name);
  const before = { friction: body.friction, restitution: body.restitution, material: body.material,
    densities: body.shapes.map(s => s.density) };
  return {
    label: `material ${name}`,
    do() { applyMaterial(body, name); },
    undo() {
      body.friction = before.friction; body.restitution = before.restitution; body.material = before.material;
      body.shapes.forEach((s, i) => { s.density = before.densities[i]; });
      resetMassData(body);
    },
  };
}
