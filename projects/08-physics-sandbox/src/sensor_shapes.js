// Sensor (trigger) shapes (task 14.3).
// A sensor detects overlaps with bodies but never produces a collision response.
// Sensor shapes: {type:'circle', x, y, r} or {type:'polygon', verts:[{x,y}...]} (convex, world space).
// Targets are {id, shape} with the same shape format. Enter / stay / exit events come from diffing the overlap set each step.

/** Create a sensor world. */
export function createSensors() {
  return { sensors: new Map(), cache: new Map(), handlers: [], stats: { enter: 0, stay: 0, exit: 0 } };
}

/** Add or replace a sensor. `tag` is free-form and `filter(targetId)` optionally restricts what it detects. */
export function addSensor(world, id, shape, opts = {}) {
  world.sensors.set(id, { id, shape, tag: opts.tag ?? null, filter: opts.filter ?? null });
}

export const removeSensor = (world, id) => world.sensors.delete(id);

/** Move a sensor's shape (e.g. when attached to a body). */
export function moveSensor(world, id, shape) {
  const s = world.sensors.get(id);
  if (!s) throw new Error(`no sensor ${id}`);
  s.shape = shape;
}

/** Subscribe to events {type:'enter'|'stay'|'exit', sensor, target, tag}. Returns unsubscribe. */
export function onSensor(world, fn) {
  world.handlers.push(fn);
  return () => { world.handlers = world.handlers.filter((h) => h !== fn); };
}

const dot = (a, b) => a.x * b.x + a.y * b.y;

function project(verts, axis) {
  let lo = Infinity, hi = -Infinity;
  for (const v of verts) { const p = dot(v, axis); if (p < lo) lo = p; if (p > hi) hi = p; }
  return [lo, hi];
}

function axesOf(verts) {
  return verts.map((v, i) => {
    const w = verts[(i + 1) % verts.length];
    const n = { x: w.y - v.y, y: v.x - w.x };
    const l = Math.hypot(n.x, n.y) || 1;
    return { x: n.x / l, y: n.y / l };
  });
}

function circlePoly(c, verts) {
  const axes = axesOf(verts);
  let best = null, bd = Infinity;
  for (const v of verts) { const d = Math.hypot(v.x - c.x, v.y - c.y); if (d < bd) { bd = d; best = v; } }
  const ca = { x: best.x - c.x, y: best.y - c.y };
  const l = Math.hypot(ca.x, ca.y);
  if (l > 0) axes.push({ x: ca.x / l, y: ca.y / l });
  for (const a of axes) {
    const [lo, hi] = project(verts, a);
    const p = dot(c, a);
    if (p + c.r < lo || p - c.r > hi) return false;
  }
  return true;
}

/** Do two shapes overlap? (touching edges count as overlap) */
export function shapesOverlap(a, b) {
  if (a.type === 'circle' && b.type === 'circle') return Math.hypot(a.x - b.x, a.y - b.y) <= a.r + b.r;
  if (a.type === 'circle') return circlePoly(a, b.verts);
  if (b.type === 'circle') return circlePoly(b, a.verts);
  for (const axis of [...axesOf(a.verts), ...axesOf(b.verts)]) {
    const [al, ah] = project(a.verts, axis);
    const [bl, bh] = project(b.verts, axis);
    if (ah < bl || bh < al) return false;
  }
  return true;
}

/** Ids of targets currently inside a sensor. */
export function sensorContents(world, sensorId, targets) {
  const s = world.sensors.get(sensorId);
  if (!s) return [];
  return targets.filter((t) => (!s.filter || s.filter(t.id)) && shapesOverlap(s.shape, t.shape)).map((t) => t.id).sort((x, y) => x - y);
}

/** Test all sensors against `targets`, dispatch enter/stay/exit events, and return them. */
export function stepSensors(world, targets) {
  const now = new Map();
  for (const s of world.sensors.values()) {
    for (const id of sensorContents(world, s.id, targets)) now.set(JSON.stringify([s.id, id]), { sensor: s.id, target: id });
  }
  const out = [];
  const emit = (type, p) => {
    out.push({ type, sensor: p.sensor, target: p.target, tag: world.sensors.get(p.sensor)?.tag ?? null });
    world.stats[type]++;
  };
  for (const [k, p] of now) emit(world.cache.has(k) ? 'stay' : 'enter', p);
  for (const [k, p] of world.cache) if (!now.has(k)) emit('exit', p);
  world.cache = now;
  for (const e of out) for (const h of world.handlers) h(e);
  return out;
}
