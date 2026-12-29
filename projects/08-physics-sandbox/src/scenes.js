// Scene registry (task 10.1): named scene builders, a loader that resets the world, and
// a built-in "empty" and "ground" scene. Later scene files call registerScene().
import { createWorld, addBody, removeBody, setGravity } from './world.js';
import { createBody, STATIC } from './body.js';
import { box } from './shapes.js';

const registry = new Map();

/** Register a scene. build(world, opts) fills the world; meta: { title, description, gravity }. */
export function registerScene(id, build, meta = {}) {
  if (typeof id !== 'string' || !id) throw new TypeError('scene id must be a non-empty string');
  if (typeof build !== 'function') throw new TypeError('scene build must be a function');
  if (registry.has(id)) throw new Error(`scene "${id}" already registered`);
  registry.set(id, { id, build, title: meta.title ?? id, description: meta.description ?? '', gravity: meta.gravity ?? null });
  return id;
}

export const hasScene = (id) => registry.has(id);
export const listScenes = () => [...registry.values()].map(({ id, title, description }) => ({ id, title, description }));
export const unregisterScene = (id) => registry.delete(id);

/** Remove every body from the world (joints/constraints live with their bodies). */
export function clearWorld(world) {
  for (const b of [...world.bodies]) removeBody(world, b);
  world.time = 0;
  world.stepCount = 0;
}

/** Add a wide static floor whose top surface is at y = top. Returns the body. */
export function addGround(world, top = 0, halfWidth = 40) {
  return addBody(world, createBody({ type: STATIC, position: { x: 0, y: top - 0.5 }, shapes: [box(halfWidth, 0.5)] }));
}

/** Load a scene into an existing world (cleared first). Returns { id, title, bodies }. */
export function loadScene(world, id, opts = {}) {
  const s = registry.get(id);
  if (!s) throw new Error(`unknown scene "${id}"; known: ${[...registry.keys()].join(', ') || 'none'}`);
  clearWorld(world);
  setGravity(world, s.gravity?.x ?? 0, s.gravity?.y ?? -9.81);
  s.build(world, opts);
  return { id, title: s.title, bodies: world.bodies.length };
}

/** Convenience: fresh world with the scene loaded. */
export function createSceneWorld(id, opts = {}) {
  const world = createWorld();
  loadScene(world, id, opts);
  return world;
}

registerScene('empty', () => {}, { title: 'Empty', description: 'Nothing but gravity.' });
registerScene('ground', (w) => { addGround(w, 0); }, { title: 'Flat ground', description: 'A single static floor.' });
