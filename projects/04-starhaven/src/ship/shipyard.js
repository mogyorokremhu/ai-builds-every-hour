// Shipyard: install/remove modules, buy hulls with trade-in. Operates on a {credits, ship} player object.
import { getHull, createShip } from './hulls.js';
import { getModule, moduleStats } from './modules.js';
import { usedVolume, capacity } from './hold.js';

export const TRADE_IN_RATE = 0.6;
export const MODULE_SELL_RATE = 0.5;
export const MAX_PER_TYPE = 2; // at most two modules of the same type per ship

export const slotsFree = (ship) => getHull(ship.hull).slots - ship.modules.length;

export function canInstall(ship, moduleId) {
  const m = getModule(moduleId);
  if (slotsFree(ship) <= 0) return { ok: false, reason: 'no free slot' };
  if (ship.modules.filter((id) => getModule(id).type === m.type).length >= MAX_PER_TYPE)
    return { ok: false, reason: `max ${MAX_PER_TYPE} ${m.type} modules` };
  return { ok: true };
}

export function buyModule(player, moduleId) {
  const m = getModule(moduleId);
  const c = canInstall(player.ship, moduleId);
  if (!c.ok) throw new Error(c.reason);
  if (player.credits < m.price) throw new Error('not enough credits');
  player.credits -= m.price;
  player.ship.modules.push(moduleId);
}

export const moduleSellValue = (moduleId) => Math.floor(getModule(moduleId).price * MODULE_SELL_RATE);

export function sellModule(player, moduleId) {
  const i = player.ship.modules.indexOf(moduleId);
  if (i < 0) throw new Error('module not installed');
  // removing a cargo pod must not leave the hold over capacity
  const after = { ...player.ship, modules: player.ship.modules.filter((_, j) => j !== i) };
  if (usedVolume(after.hold) > capacity(after, moduleStats(after).cargo)) throw new Error('hold too full to remove pod');
  player.ship.modules = after.modules;
  player.credits += moduleSellValue(moduleId);
}

/** Value of the current ship in a trade-in: hull and modules at depreciated rates. */
export function tradeInValue(ship) {
  const hull = Math.floor(getHull(ship.hull).price * TRADE_IN_RATE);
  return hull + ship.modules.reduce((s, id) => s + moduleSellValue(id), 0);
}

/** Buy a new hull; trade in the old ship. Cargo carries over if it fits, otherwise the sale is refused. */
export function buyHull(player, hullId) {
  const h = getHull(hullId);
  if (hullId === player.ship.hull) throw new Error('already flying this hull');
  const value = tradeInValue(player.ship);
  if (player.credits + value < h.price) throw new Error('not enough credits');
  const next = createShip(hullId);
  if (usedVolume(player.ship.hold) > h.cargo) throw new Error('cargo will not fit the new hull');
  next.hold = { ...player.ship.hold };
  player.credits += value - h.price;
  player.ship = next;
}
