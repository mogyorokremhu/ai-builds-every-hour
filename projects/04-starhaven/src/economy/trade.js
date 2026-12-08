// Trading: execute buy/sell against a system market, keep a profit ledger and price history.
import { quote, buyCost, sellProceeds } from './pricing.js';
import { applyTrade } from './simulation.js';
import { getGood } from './goods.js';

export const HISTORY_MAX = 30;

/** Make sure the state has the trade-related fields (safe to call repeatedly). */
export function ensureTradeState(state, markets) {
  state.player.cargo ??= {};   // {goodId: {qty, avgCost}}
  state.player.ledger ??= [];  // [{day, systemId, goodId, side, qty, total, profit}]
  state.priceHistory ??= {};   // {"systemId:goodId": [mid, ...]}
  if (markets) state.markets ??= markets;
  return state;
}

/** Record today's mid price for a system/good (keeps the last HISTORY_MAX points). */
export function recordPrice(state, systemId, goodId, mid) {
  const key = `${systemId}:${goodId}`;
  const h = (state.priceHistory[key] ??= []);
  h.push(mid);
  if (h.length > HISTORY_MAX) h.splice(0, h.length - HISTORY_MAX);
  return h;
}

/** Snapshot mid prices of all goods in the player's current system into the history. */
export function snapshotPrices(state, factionId = null) {
  const m = state.markets[state.player.location];
  for (const goodId of Object.keys(m)) recordPrice(state, state.player.location, goodId, quote(goodId, m[goodId], factionId).mid);
}

/** Buy qty units. Returns {ok, reason?, qty, total}. Only whole, positive quantities; limited by credits and stock. */
export function buy(state, goodId, qty, factionId = null) {
  qty = Math.floor(qty);
  if (!(qty > 0)) return { ok: false, reason: 'quantity must be positive', qty: 0, total: 0 };
  const sys = state.player.location, entry = state.markets[sys][goodId];
  if (!entry) return { ok: false, reason: 'good not traded here', qty: 0, total: 0 };
  const total = buyCost(goodId, entry, qty, factionId);
  if (total > state.player.credits) return { ok: false, reason: 'not enough credits', qty: 0, total };
  const moved = applyTrade(entry, 'buy', qty);
  if (moved < qty) return { ok: false, reason: 'not enough stock', qty: 0, total };
  state.player.credits -= total;
  const c = (state.player.cargo[goodId] ??= { qty: 0, avgCost: 0 });
  c.avgCost = (c.avgCost * c.qty + total) / (c.qty + qty);
  c.qty += qty;
  state.player.ledger.push({ day: state.day, systemId: sys, goodId, side: 'buy', qty, total, profit: 0 });
  return { ok: true, qty, total };
}

/** Sell qty units from cargo. Profit is proceeds minus average purchase cost. */
export function sell(state, goodId, qty, factionId = null) {
  qty = Math.floor(qty);
  if (!(qty > 0)) return { ok: false, reason: 'quantity must be positive', qty: 0, total: 0 };
  const c = state.player.cargo[goodId];
  if (!c || c.qty < qty) return { ok: false, reason: 'not enough cargo', qty: 0, total: 0 };
  const sys = state.player.location, entry = state.markets[sys][goodId];
  if (!entry) return { ok: false, reason: 'good not traded here', qty: 0, total: 0 };
  const total = sellProceeds(goodId, entry, qty, factionId);
  const profit = Math.round(total - c.avgCost * qty);
  applyTrade(entry, 'sell', qty);
  state.player.credits += total;
  c.qty -= qty;
  if (c.qty === 0) delete state.player.cargo[goodId];
  state.player.ledger.push({ day: state.day, systemId: sys, goodId, side: 'sell', qty, total, profit });
  return { ok: true, qty, total, profit };
}

/** Summary of the ledger: trade count, total profit, best single sale. */
export function ledgerSummary(ledger) {
  const sales = ledger.filter((l) => l.side === 'sell');
  const profit = sales.reduce((a, l) => a + l.profit, 0);
  const best = sales.reduce((b, l) => (!b || l.profit > b.profit ? l : b), null);
  return { trades: ledger.length, profit, best };
}

/** Unicode sparkline for a number series, e.g. "▁▃▅█". */
export function sparkline(values) {
  if (!values.length) return '';
  const bars = '▁▂▃▄▅▆▇█';
  const lo = Math.min(...values), hi = Math.max(...values);
  if (hi === lo) return bars[3].repeat(values.length);
  return values.map((v) => bars[Math.round(((v - lo) / (hi - lo)) * (bars.length - 1))]).join('');
}

/** Rows for the trade table: one per good with ask/bid, stock, owned qty and price trend. */
export function tradeRows(state, factionId = null) {
  const sys = state.player.location, m = state.markets[sys];
  return Object.keys(m).map((goodId) => {
    const q = quote(goodId, m[goodId], factionId);
    return {
      goodId, name: getGood(goodId).name, ask: q.ask, bid: q.bid, black: q.black,
      stock: Math.floor(m[goodId].supply), owned: state.player.cargo[goodId]?.qty ?? 0,
      trend: sparkline(state.priceHistory[`${sys}:${goodId}`] ?? []),
    };
  });
}
