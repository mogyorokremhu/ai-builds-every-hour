// Repairs and refuelling: per-unit prices vary by system (hash-based local factor, faction tax, station kind).
import { getHull } from './hulls.js';
import { factionTax } from '../economy/pricing.js';

export const BASE_FUEL_PRICE = 12;   // credits per fuel unit
export const BASE_REPAIR_PRICE = 25; // credits per armour point
export const STATION_FACTORS = {
  'refinery': { fuel: 0.7, repair: 1.0 },
  'shipyard': { fuel: 1.0, repair: 0.75 },
  'mining outpost': { fuel: 0.9, repair: 1.2 },
  'frontier dock': { fuel: 1.5, repair: 1.4 },
  'research lab': { fuel: 1.1, repair: 1.1 },
  'trade hub': { fuel: 1.0, repair: 1.0 },
};

/** Deterministic 0..1 value from a system id (string or number) — stable "local conditions". */
export function localRoll(id) {
  let h = 2166136261;
  for (const ch of String(id)) { h ^= ch.charCodeAt(0); h = Math.imul(h, 16777619); }
  return ((h >>> 0) % 10000) / 10000;
}

function factor(system, key) {
  const st = STATION_FACTORS[system.stationKind] ?? { fuel: 1, repair: 1 };
  const local = 0.8 + 0.4 * localRoll(`${system.id}:${key}`); // 0.8..1.2
  return st[key] * local * (1 + factionTax(system.faction ?? null));
}

export const fuelPrice = (system) => Math.round(BASE_FUEL_PRICE * factor(system, 'fuel') * 100) / 100;
export const repairPrice = (system) => Math.round(BASE_REPAIR_PRICE * factor(system, 'repair') * 100) / 100;

export const fuelNeeded = (ship) => getHull(ship.hull).fuel - ship.fuel;
export const damage = (ship) => getHull(ship.hull).armour - ship.armour;

/** Cost to refuel `units` (default: to full), rounded up to whole credits. */
export function refuelCost(ship, system, units = fuelNeeded(ship)) {
  return Math.ceil(Math.min(units, fuelNeeded(ship)) * fuelPrice(system));
}

/** Cost to repair `points` (default: all damage), rounded up. */
export function repairCost(ship, system, points = damage(ship)) {
  return Math.ceil(Math.min(points, damage(ship)) * repairPrice(system));
}

/** Buy fuel; if credits fall short, buys as much as affordable. Returns {units, cost}. */
export function refuel(player, system, units = Infinity) {
  const want = Math.min(units, fuelNeeded(player.ship));
  const price = fuelPrice(system);
  const afford = Math.floor(player.credits / price);
  const got = Math.min(want, afford);
  if (got <= 0) { if (want > 0) throw new Error('not enough credits'); return { units: 0, cost: 0 }; }
  const cost = Math.ceil(got * price);
  player.credits -= cost;
  player.ship.fuel += got;
  return { units: got, cost };
}

/** Repair armour; partial repairs when short of credits. Returns {points, cost}. */
export function repair(player, system, points = Infinity) {
  const want = Math.min(points, damage(player.ship));
  const price = repairPrice(system);
  const got = Math.min(want, Math.floor(player.credits / price));
  if (got <= 0) { if (want > 0) throw new Error('not enough credits'); return { points: 0, cost: 0 }; }
  const cost = Math.ceil(got * price);
  player.credits -= cost;
  player.ship.armour += got;
  return { points: got, cost };
}

/** Cheapest system for a service among a list: kind is 'fuel' or 'repair'. */
export function cheapest(systems, kind) {
  const f = kind === 'fuel' ? fuelPrice : repairPrice;
  return systems.reduce((best, s) => (!best || f(s) < f(best) ? s : best), null);
}
