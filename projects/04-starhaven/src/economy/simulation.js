// Market simulation: markets drift toward their production-driven equilibrium, recover from
// shocks, wander randomly a little, and react to player trades. Pure functions over plain data.
import { GOODS } from './goods.js';
import { createMarket } from './market.js';

const TARGET_STOCK = 100;
export const RECOVERY = 0.08;     // fraction of the gap to equilibrium closed per day
export const NOISE = 0.02;        // daily random wobble (relative, gaussian sd)
export const TRADE_IMPACT = 0.6;  // how strongly one traded unit shifts supply/demand
const MIN_STOCK = 5;
const MAX_STOCK = 1000;

const clampStock = (v) => Math.min(MAX_STOCK, Math.max(MIN_STOCK, v));

/** Equilibrium supply/demand for an entry given its production flow. */
export function equilibrium(entry) {
  return {
    supply: Math.max(MIN_STOCK, TARGET_STOCK * (1 + 0.25 * entry.flow)),
    demand: Math.max(MIN_STOCK, TARGET_STOCK * (1 - 0.2 * entry.flow)),
  };
}

/** Build markets for every system: {systemId: market}. */
export function createMarkets(galaxy) {
  const markets = {};
  for (const s of galaxy.systems) markets[s.id] = createMarket(s);
  return markets;
}

/** Advance one market by one day. Mutates and returns the market. */
export function tickMarket(market, rng) {
  for (const g of GOODS) {
    const e = market[g.id];
    const eq = equilibrium(e);
    e.supply += (eq.supply - e.supply) * RECOVERY + e.supply * rng.gaussian(0, NOISE);
    e.demand += (eq.demand - e.demand) * RECOVERY + e.demand * rng.gaussian(0, NOISE);
    e.supply = clampStock(Math.round(e.supply * 100) / 100);
    e.demand = clampStock(Math.round(e.demand * 100) / 100);
  }
  return market;
}

/** Advance every market by `days` days. Deterministic given the rng. */
export function tickMarkets(markets, days, rng) {
  const ids = Object.keys(markets).sort();
  for (let d = 0; d < days; d++) for (const id of ids) tickMarket(markets[id], rng);
  return markets;
}

/**
 * Apply a player trade to a market entry. Buying (player takes goods) cuts supply and bumps
 * demand a little; selling does the reverse. Returns the quantity actually moved.
 */
export function applyTrade(entry, side, qty) {
  if (!(qty > 0)) return 0;
  if (side === 'buy') {
    const moved = Math.min(qty, Math.max(0, entry.supply - MIN_STOCK));
    entry.supply = clampStock(entry.supply - moved);
    entry.demand = clampStock(entry.demand + moved * TRADE_IMPACT * 0.5);
    return moved;
  }
  if (side === 'sell') {
    entry.supply = clampStock(entry.supply + qty);
    entry.demand = clampStock(entry.demand - qty * TRADE_IMPACT * 0.5);
    return qty;
  }
  throw new Error(`unknown side: ${side}`);
}

/** Largest relative deviation of a market from equilibrium (0 = settled). */
export function deviation(market) {
  let worst = 0;
  for (const g of GOODS) {
    const e = market[g.id], eq = equilibrium(e);
    worst = Math.max(worst, Math.abs(e.supply - eq.supply) / eq.supply, Math.abs(e.demand - eq.demand) / eq.demand);
  }
  return worst;
}
