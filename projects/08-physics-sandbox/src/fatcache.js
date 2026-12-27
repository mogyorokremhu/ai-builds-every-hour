// Fattened AABB cache: a body keeps its fat box until it moves outside it, so the
// broadphase is only updated when necessary (the Box2D "enlarged proxy" trick).
import { fatten, containsBox } from './aabb.js';
import { bodyAABB } from './broadphase_brute.js';

/** Create a cache. margin = fat padding; velocityScale predicts motion by extending along v. */
export function createFatCache(margin = 0.1, velocityScale = 2) {
  return { margin, velocityScale, boxes: new Map(), moves: 0 };
}

/**
 * Refresh one body. Returns true when its fat box was (re)computed
 * (new body, or tight box escaped the old fat box).
 */
export function refreshBody(cache, body, dt = 1 / 60) {
  const tight = bodyAABB(body);
  if (!tight) { cache.boxes.delete(body.id); return false; }
  const old = cache.boxes.get(body.id);
  if (old && containsBox(old, tight)) return false;
  const fat = fatten(tight, cache.margin);
  const dx = body.v.x * dt * cache.velocityScale, dy = body.v.y * dt * cache.velocityScale;
  if (dx > 0) fat.max.x += dx; else fat.min.x += dx;
  if (dy > 0) fat.max.y += dy; else fat.min.y += dy;
  cache.boxes.set(body.id, fat);
  cache.moves++;
  return true;
}

/** Refresh all bodies of a world; returns ids whose fat box changed. */
export function refreshWorld(cache, world, dt) {
  const changed = [];
  const alive = new Set();
  for (const b of world.bodies) {
    alive.add(b.id);
    if (refreshBody(cache, b, dt)) changed.push(b.id);
  }
  for (const id of cache.boxes.keys()) if (!alive.has(id)) cache.boxes.delete(id);
  return changed;
}

export const fatBox = (cache, body) => cache.boxes.get(body.id) ?? null;
