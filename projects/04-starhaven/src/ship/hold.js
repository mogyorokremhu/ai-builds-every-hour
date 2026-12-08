// Cargo hold logic: capacity is measured in volume units (goods have per-unit volume).
import { getGood, isIllegal } from '../economy/goods.js';
import { getHull } from './hulls.js';

/** Total volume currently stored in a hold ({goodId: qty}). */
export function usedVolume(hold) {
  let v = 0;
  for (const [id, qty] of Object.entries(hold)) v += getGood(id).volume * qty;
  return v;
}

export const capacity = (ship, extra = 0) => getHull(ship.hull).cargo + extra;
export const freeVolume = (ship, extra = 0) => capacity(ship, extra) - usedVolume(ship.hold);

/** Max units of a good that still fit. */
export function maxFit(ship, goodId, extra = 0) {
  return Math.max(0, Math.floor(freeVolume(ship, extra) / getGood(goodId).volume));
}

/** Add cargo; throws if it does not fit. Returns the new quantity of that good. */
export function addCargo(ship, goodId, qty, extra = 0) {
  if (!Number.isInteger(qty) || qty <= 0) throw new Error('quantity must be a positive integer');
  if (qty > maxFit(ship, goodId, extra)) throw new Error('not enough cargo space');
  ship.hold[goodId] = (ship.hold[goodId] || 0) + qty;
  return ship.hold[goodId];
}

/** Remove cargo; throws if not enough is held. Empty entries are deleted. */
export function removeCargo(ship, goodId, qty) {
  if (!Number.isInteger(qty) || qty <= 0) throw new Error('quantity must be a positive integer');
  const have = ship.hold[goodId] || 0;
  if (qty > have) throw new Error('not enough cargo held');
  if (have === qty) delete ship.hold[goodId];
  else ship.hold[goodId] = have - qty;
}

/** Flagged contraband entries: [{id, name, qty}]. */
export function illegalCargo(ship) {
  return Object.entries(ship.hold)
    .filter(([id]) => isIllegal(id))
    .map(([id, qty]) => ({ id, name: getGood(id).name, qty }));
}

export const hasContraband = (ship) => illegalCargo(ship).length > 0;

/** Fraction of the hold in use, 0..1. */
export const fillRatio = (ship, extra = 0) => usedVolume(ship.hold) / capacity(ship, extra);
