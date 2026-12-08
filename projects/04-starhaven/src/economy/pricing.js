// Price model: mid price from scarcity, bid/ask spread, faction taxes, black-market premium.
import { getGood } from './goods.js';
import { scarcity } from './market.js';
import { FACTION_DEFS } from '../world/factions.js';

export const SPREAD = 0.08;          // total bid/ask gap around the mid price
export const MIN_MULT = 0.4;         // price floor as multiple of base
export const MAX_MULT = 3.0;         // price ceiling as multiple of base
export const BLACK_MARKET_PREMIUM = 0.25;

const clamp = (x, lo, hi) => Math.min(hi, Math.max(lo, x));

/** Tax rate for a faction id (0 for unknown / unowned space). */
export function factionTax(factionId) {
  const f = FACTION_DEFS.find((d) => d.id === factionId);
  return f ? f.tax : 0;
}

/** Mid price (before spread and tax) from a market entry. Smoothly rises with scarcity. */
export function midPrice(goodId, entry) {
  const g = getGood(goodId);
  const mult = clamp(Math.pow(scarcity(entry), 0.8), MIN_MULT, MAX_MULT);
  return g.base * mult;
}

/**
 * Quote for buying from / selling to a market.
 * ask = what the player pays per unit, bid = what the player receives per unit.
 * Taxes: buyer pays tax on top, seller loses tax from proceeds. Contraband skips tax
 * but trades at a black-market premium on the ask and a discount on the bid.
 */
export function quote(goodId, entry, factionId = null) {
  const g = getGood(goodId);
  const mid = midPrice(goodId, entry);
  const black = g.legality === 'contraband';
  const tax = black ? 0 : factionTax(factionId);
  const prem = black ? BLACK_MARKET_PREMIUM : 0;
  const ask = mid * (1 + SPREAD / 2 + prem) * (1 + tax);
  const bid = mid * (1 - SPREAD / 2 - prem) * (1 - tax);
  return { mid: round2(mid), ask: round2(ask), bid: round2(bid), tax, black };
}

const round2 = (x) => Math.round(x * 100) / 100;

/** Total cost of buying `qty` units; each unit nudges the price (market impact) so big orders cost more. */
export function buyCost(goodId, entry, qty, factionId = null) {
  let total = 0;
  const e = { ...entry };
  for (let i = 0; i < qty; i++) {
    total += quote(goodId, e, factionId).ask;
    e.supply = Math.max(1, e.supply - 1);
  }
  return Math.round(total);
}

/** Total proceeds from selling `qty` units, with the market absorbing stock as you sell. */
export function sellProceeds(goodId, entry, qty, factionId = null) {
  let total = 0;
  const e = { ...entry };
  for (let i = 0; i < qty; i++) {
    total += quote(goodId, e, factionId).bid;
    e.supply += 1;
  }
  return Math.round(total);
}
