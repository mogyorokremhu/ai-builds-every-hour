// Game clock: advancing days while travelling ticks markets and market events forward.
// Deterministic: each day uses an RNG seeded from (game seed, day number), so replays match.
import { RNG } from '../core/rng.js';
import { advanceDays, addLog } from '../core/state.js';
import { tickMarkets } from '../economy/simulation.js';
import { stepEvents, describeEvent } from '../economy/events.js';
import { snapshotPrices } from '../economy/trade.js';
import { advanceWars } from '../factions/wars.js';
import { expireContracts } from '../missions/journal.js';
import { collectWarNews, pushNews, marketHeadline } from '../factions/news.js';

export const MAX_STEP_DAYS = 60;

/** RNG for a given calendar day of a game (same seed + day -> same stream). */
export function dayRng(state, day = state.day) {
  return new RNG(`${state.seed}:day:${day}`);
}

/**
 * Pass `days` game days. For every day: advance the calendar, tick all markets by one day,
 * then step the random event system. Returns a summary {days, started[], ended[]}.
 */
export function passDays(state, days) {
  const n = Math.max(0, Math.min(MAX_STEP_DAYS, Math.floor(days)));
  const summary = { days: n, started: [], ended: [] };
  if (!state.markets) { advanceDays(state, n); summary.expiredContracts = state.missions ? expireContracts(state) : []; return summary; }
  for (let i = 0; i < n; i++) {
    advanceDays(state, 1);
    const rng = dayRng(state);
    tickMarkets(state.markets, 1, rng);
    const { started, ended } = stepEvents(state, state.markets, rng);
    if (started) { summary.started.push(started); pushNews(state, 'market', marketHeadline(state, started)); addLog(state, `News: ${describeEvent(started, state.galaxy)}`); }
    for (const e of ended) { summary.ended.push(e); addLog(state, `Over: ${describeEvent(e, state.galaxy)}`); }
  }
  if (state.priceHistory) snapshotPrices(state);
  summary.captures = advanceWars(state);
  collectWarNews(state);
  summary.expiredContracts = state.missions ? expireContracts(state) : [];
  for (const c of summary.captures) addLog(state, `War: ${c.to} captured system ${c.system} from ${c.from}`);
  return summary;
}

/** "Day 12" style label plus a coarse 30-day month/year for display. */
export function formatDate(day) {
  const d = Math.max(1, Math.floor(day)) - 1;
  return { day, year: 1 + Math.floor(d / 360), month: 1 + Math.floor((d % 360) / 30), dom: 1 + (d % 30) };
}
export const dateLabel = (day) => { const f = formatDate(day); return `Y${f.year} M${f.month} D${f.dom}`; };

/** Travel along a planned route: spend fuel, pass the days, arrive. Returns the summary or null if unaffordable. */
export function travel(state, route, moveTo) {
  const ship = state.player.ship;
  if (ship && ship.fuel < route.fuel) return null;
  if (ship) ship.fuel -= route.fuel;
  const summary = passDays(state, route.days);
  moveTo(state, route.path[route.path.length - 1]);
  if (state.markets && state.priceHistory) snapshotPrices(state);
  return summary;
}
