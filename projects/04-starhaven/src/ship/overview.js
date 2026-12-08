// Ship overview: a pure view-model for the ship/inventory panel (no DOM), so it can be unit-tested.
import { getHull, createShip, STARTER_HULL } from './hulls.js';
import { getModule, moduleStats } from './modules.js';
import { capacity, usedVolume, freeVolume, illegalCargo } from './hold.js';
import { slotsFree, canInstall, moduleSellValue, tradeInValue, MAX_PER_TYPE } from './shipyard.js';
import { fuelNeeded, damage } from './repairs.js';

/** Make sure the player owns a ship (older saves have none). Returns the ship. */
export function ensureShip(player) {
  if (!player.ship) player.ship = createShip(STARTER_HULL);
  return player.ship;
}

/** Everything the panel shows, as plain data. */
export function shipOverview(ship) {
  const hull = getHull(ship.hull);
  const stats = moduleStats(ship);
  const cap = capacity(ship, stats.cargo);
  return {
    hull: hull.name,
    role: hull.role,
    cargo: { used: usedVolume(ship.hold), capacity: cap, free: freeVolume(ship, stats.cargo) },
    fuel: { now: ship.fuel, max: hull.fuel, missing: fuelNeeded(ship) },
    armour: { now: ship.armour, max: hull.armour, missing: damage(ship) },
    slots: { used: ship.modules.length, total: hull.slots, free: slotsFree(ship) },
    stats,
    modules: ship.modules.map((id) => ({ id, name: getModule(id).name, type: getModule(id).type, sellValue: moduleSellValue(id) })),
    contraband: illegalCargo(ship),
    tradeIn: tradeInValue(ship),
  };
}

/** Which catalogue modules can currently be installed, with the reason when they cannot. */
export function installOptions(ship, catalogue) {
  return catalogue.map((m) => ({ id: m.id, name: m.name, price: m.price, ...canInstall(ship, m.id) }));
}

/** A text bar like [#####-----] 50% used by the panel. */
export function bar(now, max, width = 10) {
  const f = max > 0 ? Math.max(0, Math.min(1, now / max)) : 0;
  const n = Math.round(f * width);
  return `[${'#'.repeat(n)}${'-'.repeat(width - n)}] ${Math.round(f * 100)}%`;
}

export { MAX_PER_TYPE };
