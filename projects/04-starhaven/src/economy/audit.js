// Headless economy audit: a greedy arbitrage bot trades for N game days against the real
// market model (pricing, trade impact, daily recovery) and reports whether profits run away.
import { RNG } from '../core/rng.js';
import { generateGalaxy } from '../world/galaxy.js';
import { createMarkets, tickMarkets, applyTrade } from './simulation.js';
import { quote } from './pricing.js';
import { GOODS } from './goods.js';

export const DEFAULTS = { seed: 'audit', days: 1000, capacity: 60, range: 160, credits: 1000, speed: 55, tax: 0.05 };

const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);

/** Best legal single-good haul from system `from` to any system in range. Null if nothing profitable. */
export function bestHaul(galaxy, markets, from, opts) {
  let best = null;
  for (const to of galaxy.systems) {
    if (to.id === from.id) continue;
    const d = dist(from, to);
    if (d > opts.range) continue;
    const days = Math.max(1, Math.ceil(d / opts.speed));
    for (const g of GOODS) {
      if (g.legality !== 'legal') continue;
      const buy = quote(g.id, markets[from.id][g.id], null);
      const sellQ = quote(g.id, markets[to.id][g.id], null);
      const margin = sellQ.bid * (1 - opts.tax) - buy.ask;
      if (margin <= 0) continue;
      const units = Math.min(Math.floor(opts.capacity / g.volume), Math.floor(opts.credits / buy.ask));
      if (units < 1) continue;
      const rate = (margin * units) / days;
      if (!best || rate > best.rate) best = { goodId: g.id, to: to.id, days, units, rate };
    }
  }
  return best;
}

/** Run the bot. Returns {days, finalCredits, series: [credits every 50 days], perDay, quarters}. */
export function runAudit(options = {}) {
  const opts = { ...DEFAULTS, ...options };
  const galaxy = generateGalaxy(opts.seed);
  const rng = new RNG(`audit:${opts.seed}`);
  const markets = createMarkets(galaxy);
  tickMarkets(markets, 20, rng);
  let credits = opts.credits, day = 0, loc = galaxy.systems[0];
  const series = [], daily = new Array(opts.days + 1).fill(0);
  let trips = 0, idle = 0;
  const advance = (n) => { tickMarkets(markets, n, rng); day += n; };

  while (day < opts.days) {
    const plan = bestHaul(galaxy, markets, loc, { ...opts, credits });
    if (!plan) {   // nothing to do here: hop to the nearest system and wait a day
      const next = galaxy.systems.filter((s) => s.id !== loc.id).sort((a, b) => dist(loc, a) - dist(loc, b))[0];
      advance(Math.max(1, Math.ceil(dist(loc, next) / opts.speed)));
      loc = next; idle++;
      continue;
    }
    // Buy unit by unit so price impact is paid for.
    let spent = 0, bought = 0;
    const entry = markets[loc.id][plan.goodId];
    for (let i = 0; i < plan.units; i++) {
      const ask = quote(plan.goodId, entry, null).ask;
      if (spent + ask > credits || entry.supply <= 6) break;
      spent += ask; bought += applyTrade(entry, 'buy', 1);
    }
    if (!bought) { advance(1); idle++; continue; }
    advance(plan.days);
    const dest = galaxy.systems[plan.to], dEntry = markets[dest.id][plan.goodId];
    let earned = 0;
    for (let i = 0; i < bought; i++) { earned += quote(plan.goodId, dEntry, null).bid * (1 - opts.tax); applyTrade(dEntry, 'sell', 1); }
    credits += earned - spent;
    daily[Math.min(day, opts.days)] += earned - spent;
    loc = dest; trips++;
    if (series.length < Math.floor(day / 50)) series.push(Math.round(credits));
  }
  const q = Math.floor(opts.days / 4);
  const quarters = [0, 1, 2, 3].map((i) => daily.slice(i * q, (i + 1) * q + (i === 3 ? 1 : 0)).reduce((a, b) => a + b, 0) / q);
  return { days: opts.days, finalCredits: Math.round(credits), perDay: (credits - opts.credits) / opts.days, quarters, series, trips, idle };
}

/** Runaway = profit/day in the last quarter more than `factor` times the first quarter's. */
export function isRunaway(result, factor = 2.5) {
  const [first, , , last] = result.quarters;
  return first > 0 && last > first * factor;
}
