// Replay / autoplay demo: a trading bot plays a seeded game while *recording* every market
// action. The recording can be replayed against fresh markets and must reproduce the same
// credits and checksum, which proves runs are deterministic and powers the in-game demo mode.
import { RNG, hashSeed } from '../core/rng.js';
import { generateGalaxy } from '../world/galaxy.js';
import { createMarkets, tickMarkets, applyTrade } from './simulation.js';
import { quote } from './pricing.js';
import { bestHaul, DEFAULTS } from './audit.js';

const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
const TAX = DEFAULTS.tax;

function fresh(seed) {
  const galaxy = generateGalaxy(seed);
  const rng = new RNG(`demo:${seed}`);
  const markets = createMarkets(galaxy);
  tickMarkets(markets, 20, rng);
  return { galaxy, rng, markets };
}

/** Apply one recorded action; returns the credit change it caused. Shared by recorder and replayer. */
function step(ctx, a) {
  if (a.t === 'wait') { tickMarkets(ctx.markets, a.days, ctx.rng); return 0; }
  const entry = ctx.markets[a.sys][a.good];
  let total = 0;
  for (let i = 0; i < a.n; i++) {
    const q = quote(a.good, entry, null);
    if (a.t === 'buy') { total -= q.ask; applyTrade(entry, 'buy', 1); }
    else { total += q.bid * (1 - TAX); applyTrade(entry, 'sell', 1); }
  }
  return total;
}

/** Record a demo: the bot trades for `days` game days. Returns {seed, days, actions, finalCredits, checksum}. */
export function recordDemo(seed = 'demo', days = 120, options = {}) {
  const opts = { ...DEFAULTS, ...options };
  const ctx = fresh(seed);
  let credits = opts.credits, day = 0, loc = ctx.galaxy.systems[0];
  const actions = [];
  const run = (a) => { actions.push(a); return step(ctx, a); };
  while (day < days) {
    const plan = bestHaul(ctx.galaxy, ctx.markets, loc, { ...opts, credits });
    if (!plan) {
      const next = ctx.galaxy.systems.filter((s) => s.id !== loc.id).sort((a, b) => dist(loc, a) - dist(loc, b))[0];
      const w = Math.max(1, Math.ceil(dist(loc, next) / opts.speed));
      run({ t: 'wait', days: w, note: `drift to ${next.name ?? next.id}` }); day += w; loc = next;
      continue;
    }
    // Only buy what the market will actually sell at affordable prices.
    const entry = ctx.markets[loc.id][plan.goodId];
    let n = 0, spent = 0;
    for (let i = 0; i < plan.units; i++) {
      const ask = quote(plan.goodId, entry, null).ask;
      if (spent + ask > credits || entry.supply - i <= 6) break;
      spent += ask; n++;
    }
    if (!n) { run({ t: 'wait', days: 1, note: 'idle' }); day += 1; continue; }
    credits += run({ t: 'buy', sys: loc.id, good: plan.goodId, n, day });
    run({ t: 'wait', days: plan.days, note: `fly to ${ctx.galaxy.systems[plan.to].name ?? plan.to}` }); day += plan.days;
    credits += run({ t: 'sell', sys: plan.to, good: plan.goodId, n, day });
    loc = ctx.galaxy.systems[plan.to];
  }
  const finalCredits = Math.round(credits);
  return { seed, days, actions, finalCredits, checksum: demoChecksum(actions, finalCredits) };
}

/** Deterministic checksum of an action list + result. */
export function demoChecksum(actions, finalCredits) {
  return hashSeed(JSON.stringify(actions.map((a) => [a.t, a.sys, a.good, a.n, a.days])) + `|${finalCredits}`).toString(16).padStart(8, '0');
}

/** Replay a recording against fresh markets. Returns {ok, finalCredits, checksum}. */
export function replayDemo(demo, options = {}) {
  const opts = { ...DEFAULTS, ...options };
  const ctx = fresh(demo.seed);
  let credits = opts.credits;
  for (const a of demo.actions) credits += step(ctx, a);
  const finalCredits = Math.round(credits);
  const checksum = demoChecksum(demo.actions, finalCredits);
  return { ok: finalCredits === demo.finalCredits && checksum === demo.checksum, finalCredits, checksum };
}

/** Human-readable captions for each action, used by the demo overlay. */
export function describeAction(a, galaxy) {
  const nm = (id) => galaxy?.systems?.[id]?.name ?? `system ${id}`;
  if (a.t === 'wait') return `⏩ ${a.note ?? 'wait'} (${a.days}d)`;
  return a.t === 'buy' ? `🛒 buy ${a.n} ${a.good} at ${nm(a.sys)}` : `💰 sell ${a.n} ${a.good} at ${nm(a.sys)}`;
}

/** Step through a demo on a timer. `timer` = {set(fn, ms), clear(id)} so it is testable. Returns {stop}. */
export function playDemo(demo, galaxy, onLine, { ms = 700, timer = { set: setTimeout, clear: clearTimeout }, onDone = () => {} } = {}) {
  let i = 0, id = null, stopped = false;
  const tick = () => {
    if (stopped) return;
    if (i >= demo.actions.length) { onLine(`✔ demo finished: ${demo.finalCredits} cr after ${demo.days} days`); onDone(); return; }
    onLine(describeAction(demo.actions[i++], galaxy));
    id = timer.set(tick, ms);
  };
  tick();
  return { stop() { stopped = true; if (id !== null) timer.clear(id); } };
}
