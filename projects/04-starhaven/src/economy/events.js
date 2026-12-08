// Random market events: shortage, glut, festival, embargo. Each lasts a number of game days.
// Events are plain objects kept in a list (state.events); pure helpers act on markets.
import { GOODS, getGood } from './goods.js';

export const EVENT_TYPES = {
  shortage: { label: 'Shortage', weight: 4, duration: [4, 10], supplyMul: 0.85, demandMul: 1.0, scope: 'good' },
  glut:     { label: 'Glut',     weight: 4, duration: [4, 10], supplyMul: 1.15, demandMul: 1.0, scope: 'good' },
  festival: { label: 'Festival', weight: 2, duration: [3, 7],  supplyMul: 1.0,  demandMul: 1.18, scope: 'goods',
              goods: ['food', 'luxuries', 'textiles', 'stimulants'] },
  embargo:  { label: 'Embargo',  weight: 1, duration: [6, 14], supplyMul: 1.0,  demandMul: 1.0, scope: 'good' },
};

let nextId = 1;

/** Create an event. `goods` is an array of good ids it affects. */
export function createEvent(type, systemId, goods, startDay, duration) {
  const def = EVENT_TYPES[type];
  if (!def) throw new Error(`unknown event type: ${type}`);
  goods.forEach(getGood);
  return { id: nextId++, type, systemId, goods: [...goods], startDay, duration, endDay: startDay + duration };
}

export const isActive = (ev, day) => day >= ev.startDay && day < ev.endDay;
export const activeEvents = (events, day) => events.filter((e) => isActive(e, day));

/** Roll for a new event in one random system. Returns the event or null. */
export function rollEvent(galaxy, day, rng, chance = 0.25) {
  if (!rng.chance(chance)) return null;
  const type = rng.weighted(Object.entries(EVENT_TYPES).map(([k, d]) => [k, d.weight]));
  const def = EVENT_TYPES[type];
  const system = rng.pick(galaxy.systems);
  const goods = def.goods ? [...def.goods] : [rng.pick(GOODS.filter((g) => g.legality !== 'contraband')).id];
  return createEvent(type, system.id, goods, day, rng.int(def.duration[0], def.duration[1]));
}

/** Push active events' pressure onto the markets (call once per day, before/after tickMarkets). */
export function applyEvents(markets, events, day) {
  for (const ev of activeEvents(events, day)) {
    const def = EVENT_TYPES[ev.type];
    const market = markets[ev.systemId];
    if (!market) continue;
    for (const id of ev.goods) {
      market[id].supply = Math.max(5, market[id].supply * def.supplyMul);
      market[id].demand = Math.max(5, market[id].demand * def.demandMul);
    }
  }
  return markets;
}

/** Is trading this good in this system blocked by an active embargo? */
export function isEmbargoed(events, systemId, goodId, day) {
  return activeEvents(events, day).some((e) => e.type === 'embargo' && e.systemId === systemId && e.goods.includes(goodId));
}

/** Remove expired events; returns the ones that ended. */
export function expireEvents(events, day) {
  const ended = events.filter((e) => day >= e.endDay);
  for (const e of ended) events.splice(events.indexOf(e), 1);
  return ended;
}

/** Human-readable one-liner for the log / news. */
export function describeEvent(ev, galaxy) {
  const sys = galaxy.systems[ev.systemId]?.name ?? `system ${ev.systemId}`;
  const names = ev.goods.map((g) => getGood(g).name).join(', ');
  const left = ev.duration;
  return `${EVENT_TYPES[ev.type].label} at ${sys}: ${names} (${left} days)`;
}

/** One day of the event system: roll, apply, expire. Returns {started, ended}. */
export function stepEvents(state, markets, rng) {
  state.events ??= [];
  const started = rollEvent(state.galaxy, state.day, rng);
  if (started) state.events.push(started);
  applyEvents(markets, state.events, state.day);
  const ended = expireEvents(state.events, state.day);
  return { started, ended };
}
