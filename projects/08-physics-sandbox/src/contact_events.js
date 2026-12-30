// Contact begin/end event callbacks (task 14.2).
// Diffs the set of *touching* contacts between steps and queues begin / persist / end events.
// Callbacks are dispatched after the step (never mid-solve), globally or per body.
import { updatePairs, createPairCache, removeBodyPairs } from './pair_cache.js';

/** Create an event hub. `info` remembers the latest contact data for each live pair. */
export function createContactEvents() {
  return { cache: createPairCache(), info: new Map(), global: {}, perBody: new Map(), queue: [], stats: { begin: 0, persist: 0, end: 0 } };
}

const key = (a, b) => (a < b ? `${a}:${b}` : `${b}:${a}`);

/** Register global handlers: {begin, persist, end}(event). Returns an unsubscribe function. */
export function onContact(hub, handlers) {
  const entry = { ...handlers };
  hub.perBody.set(entry, null);
  return () => hub.perBody.delete(entry);
}

/** Register handlers for contacts involving one body id. Returns an unsubscribe function. */
export function onBodyContact(hub, bodyId, handlers) {
  const entry = { ...handlers };
  hub.perBody.set(entry, bodyId);
  return () => hub.perBody.delete(entry);
}

/**
 * Feed this step's contacts: [{a, b, normal:{x,y}, points:[{x,y}], impulse}] (a, b are body ids).
 * Only contacts with at least one point count as touching. Queues events and returns them.
 */
export function stepContactEvents(hub, contacts) {
  const touching = [];
  const data = new Map();
  for (const c of contacts) {
    if (!c.points || c.points.length === 0) continue;
    touching.push([c.a, c.b]);
    data.set(key(c.a, c.b), c);
  }
  const ev = updatePairs(hub.cache, touching);
  const out = [];
  const make = (type, a, b, c) => ({
    type, a, b,
    normal: c ? { ...c.normal } : null,
    point: c && c.points.length ? { x: c.points.reduce((s, p) => s + p.x, 0) / c.points.length, y: c.points.reduce((s, p) => s + p.y, 0) / c.points.length } : null,
    impulse: c ? c.impulse ?? 0 : 0,
    age: type === 'end' ? 0 : hub.cache.pairs.get(key(a, b))?.age ?? 1,
  });
  for (const [a, b] of ev.begin) { const c = data.get(key(a, b)); hub.info.set(key(a, b), c); out.push(make('begin', a, b, c)); }
  for (const [a, b] of ev.persist) { const c = data.get(key(a, b)); hub.info.set(key(a, b), c); out.push(make('persist', a, b, c)); }
  for (const [a, b] of ev.end) { out.push(make('end', a, b, hub.info.get(key(a, b)))); hub.info.delete(key(a, b)); }
  for (const e of out) hub.stats[e.type]++;
  hub.queue.push(...out);
  return out;
}

/** Drop a destroyed body: queues end events for its live contacts. */
export function removeBodyEvents(hub, id) {
  const ended = removeBodyPairs(hub.cache, id);
  const out = ended.map(([a, b]) => {
    const c = hub.info.get(key(a, b));
    hub.info.delete(key(a, b));
    hub.stats.end++;
    return { type: 'end', a, b, normal: c ? { ...c.normal } : null, point: null, impulse: 0, age: 0 };
  });
  hub.queue.push(...out);
  return out;
}

/** Dispatch queued events to handlers (call after the step) and clear the queue. Returns count dispatched. */
export function flushContactEvents(hub) {
  const q = hub.queue;
  hub.queue = [];
  for (const e of q) {
    for (const [h, body] of [...hub.perBody]) {
      if (body !== null && body !== e.a && body !== e.b) continue;
      h[e.type]?.(e);
    }
  }
  return q.length;
}

/** Is this pair currently touching? */
export const isTouching = (hub, a, b) => hub.cache.pairs.has(key(a, b));

/** Ids of bodies currently touching `id`. */
export function touchingBodies(hub, id) {
  const r = [];
  for (const p of hub.cache.pairs.values()) if (p.a === id) r.push(p.b); else if (p.b === id) r.push(p.a);
  return r.sort((x, y) => x - y);
}
