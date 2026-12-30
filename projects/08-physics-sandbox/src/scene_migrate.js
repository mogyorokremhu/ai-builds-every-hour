// Scene migration by version number (task 11.7). Old files are upgraded step by step
// (v0 -> v1 -> ...) until they reach SCENE_VERSION, then deserialized as usual.
// v0 (legacy, also "no version field"): gravity as [x, y], bodies with pos:[x,y] and rotation,
// velocities as vel:[x,y], and body type spelled "dyn"/"stat"/"kin".
import { SCENE_VERSION } from './scene_schema.js';
import { deserializeScene } from './scene_deserialize.js';

const TYPE_ALIASES = { dyn: 'dynamic', stat: 'static', kin: 'kinematic' };
const toVec = (v) => (Array.isArray(v) ? { x: v[0], y: v[1] } : v);

/** Registry: migrations[n] upgrades a version-n scene to version n+1 (returns a new object). */
export const migrations = {
  0(scene) {
    const out = { ...scene, version: 1 };
    if (scene.gravity !== undefined) out.gravity = toVec(scene.gravity);
    out.bodies = (scene.bodies ?? []).map((b) => {
      const nb = { ...b };
      if (nb.pos !== undefined) { nb.position = toVec(nb.pos); delete nb.pos; }
      if (nb.rotation !== undefined) { nb.angle = nb.rotation; delete nb.rotation; }
      if (nb.vel !== undefined) { nb.linearVelocity = toVec(nb.vel); delete nb.vel; }
      if (nb.type in TYPE_ALIASES) nb.type = TYPE_ALIASES[nb.type];
      return nb;
    });
    return out;
  },
};

/** Version of a raw scene; a missing version counts as legacy 0. */
export function sceneVersionOf(scene) {
  if (scene === null || typeof scene !== 'object') throw new Error('scene must be an object');
  const v = scene.version ?? 0;
  if (!Number.isInteger(v) || v < 0) throw new Error(`scene version must be a non-negative integer, got ${JSON.stringify(v)}`);
  return v;
}

/** True when the scene is older than the current format. */
export const needsMigration = (scene) => sceneVersionOf(scene) < SCENE_VERSION;

/**
 * Upgrade a scene to `target` (default SCENE_VERSION). Returns { scene, from, to, steps }.
 * The input is never mutated. Throws for scenes newer than supported or with a missing step.
 */
export function migrateScene(scene, target = SCENE_VERSION) {
  const from = sceneVersionOf(scene);
  if (from > target) throw new Error(`scene version ${from} is newer than supported ${target}`);
  let cur = scene;
  let v = from;
  const steps = [];
  while (v < target) {
    const step = migrations[v];
    if (typeof step !== 'function') throw new Error(`no migration from version ${v}`);
    cur = step(cur);
    steps.push(`${v}->${v + 1}`);
    v += 1;
  }
  return { scene: cur, from, to: v, steps };
}

/** Migrate then deserialize: the entry point for loading files of any age. */
export function loadAnyVersion(scene) {
  return { ...deserializeScene(migrateScene(scene).scene), migrated: needsMigration(scene) };
}
