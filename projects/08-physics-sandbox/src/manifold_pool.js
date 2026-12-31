// Object pooling for manifolds and contact points (task 18.3).
// A frame arena hands out reusable manifold objects so the narrowphase allocates nothing in steady state.
// Manifold shape matches collide_circle.js: { normal: {x,y}, points: [{ point: {x,y}, separation }] }.

/** Generic free-list pool. `make` builds a fresh object, `reset` returns one to a clean state. */
export function createPool(make, reset = () => {}) {
  return { make, reset, free: [], created: 0, acquired: 0, released: 0 };
}

export function acquire(pool) {
  pool.acquired++;
  if (pool.free.length) return pool.free.pop();
  pool.created++;
  return pool.make();
}

export function release(pool, obj) {
  pool.reset(obj);
  pool.released++;
  pool.free.push(obj);
}

/** Number of objects handed out and not yet returned. */
export const outstanding = (pool) => pool.acquired - pool.released;

const makePoint = () => ({ point: { x: 0, y: 0 }, separation: 0 });
const makeManifold = () => ({ normal: { x: 0, y: 0 }, points: [], count: 0 });

/** Manifold arena: manifolds and their points are recycled together by `endFrame`. */
export function createManifoldArena() {
  return {
    manifolds: createPool(makeManifold, (m) => { m.count = 0; m.normal.x = 0; m.normal.y = 0; }),
    points: createPool(makePoint, (p) => { p.point.x = 0; p.point.y = 0; p.separation = 0; }),
    live: [],
    frames: 0,
    peak: 0,
  };
}

/** Get a clean manifold for this frame. */
export function newManifold(arena, nx = 0, ny = 0) {
  const m = acquire(arena.manifolds);
  m.normal.x = nx; m.normal.y = ny;
  m.points.length = 0;
  arena.live.push(m);
  if (arena.live.length > arena.peak) arena.peak = arena.live.length;
  return m;
}

/** Append a contact point to a manifold from the point pool. */
export function addPoint(arena, m, x, y, separation) {
  const p = acquire(arena.points);
  p.point.x = x; p.point.y = y; p.separation = separation;
  m.points.push(p);
  m.count = m.points.length;
  return p;
}

/** Return every live manifold and its points to the pools. Call once per step after the solver. */
export function endFrame(arena) {
  for (const m of arena.live) {
    for (const p of m.points) release(arena.points, p);
    release(arena.manifolds, m);
    m.points.length = 0;
  }
  arena.live.length = 0;
  arena.frames++;
}

/** Circle-circle narrowphase writing into the arena. Returns the manifold or null. */
export function pooledCircleCircle(arena, ca, ra, cb, rb) {
  const dx = cb.x - ca.x, dy = cb.y - ca.y, r = ra + rb;
  const d2 = dx * dx + dy * dy;
  if (d2 > r * r) return null;
  const d = Math.sqrt(d2);
  const nx = d > 1e-12 ? dx / d : 1, ny = d > 1e-12 ? dy / d : 0;
  const m = newManifold(arena, nx, ny);
  const sep = d - r;
  addPoint(arena, m, ca.x + nx * (ra + sep / 2), ca.y + ny * (ra + sep / 2), sep);
  return m;
}

/** Allocation summary: how many objects were ever created vs. reused. */
export function poolStats(arena) {
  const f = (p) => ({ created: p.created, acquired: p.acquired, reused: p.acquired - p.created, free: p.free.length });
  return { frames: arena.frames, peakManifolds: arena.peak, manifolds: f(arena.manifolds), points: f(arena.points) };
}
