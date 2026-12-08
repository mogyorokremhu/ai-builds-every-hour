import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame, moveTo } from '../src/core/state.js';
import { createMarkets } from '../src/economy/simulation.js';
import { ensureTradeState } from '../src/economy/trade.js';
import { passDays, travel, formatDate, dateLabel, dayRng, MAX_STEP_DAYS } from '../src/world/clock.js';

const fresh = (seed = 'clk') => { const s = newGame(seed); ensureTradeState(s, createMarkets(s.galaxy)); return s; };

test('passDays advances the calendar and ticks markets', () => {
  const s = fresh(); const before = JSON.stringify(s.markets);
  const sum = passDays(s, 5);
  assert.equal(s.day, 6); assert.equal(sum.days, 5);
  assert.notEqual(JSON.stringify(s.markets), before);
});
test('passing days is deterministic per seed', () => {
  const a = fresh(), b = fresh();
  passDays(a, 12); passDays(b, 12);
  assert.deepEqual(a.markets, b.markets); assert.deepEqual(a.events, b.events);
});
test('splitting a trip into steps equals one long step', () => {
  const a = fresh(), b = fresh();
  passDays(a, 8); passDays(b, 3); passDays(b, 5);
  assert.deepEqual(a.markets, b.markets);
});
test('negative, fractional and huge days are clamped', () => {
  const s = fresh();
  assert.equal(passDays(s, -4).days, 0); assert.equal(s.day, 1);
  assert.equal(passDays(s, 2.9).days, 2);
  assert.equal(passDays(s, 1e6).days, MAX_STEP_DAYS);
});
test('without markets only the calendar moves', () => {
  const s = newGame('nomkt'); passDays(s, 3); assert.equal(s.day, 4);
});
test('events start and end during long trips, logging news', () => {
  const s = fresh('events'); const sum = passDays(s, 60);
  assert.ok(sum.started.length > 0);
  assert.ok(s.log.some((l) => l.text.startsWith('News:')));
});
test('travel spends fuel, passes days, arrives; refuses when short on fuel', () => {
  const s = fresh(); s.player.ship = { fuel: 10 };
  const dest = (s.player.location + 1) % s.galaxy.systems.length;
  const route = { fuel: 4, days: 3, path: [s.player.location, dest] };
  assert.ok(travel(s, route, moveTo));
  assert.equal(s.player.ship.fuel, 6); assert.equal(s.day, 4); assert.equal(s.player.location, dest);
  assert.equal(travel(s, { ...route, fuel: 99 }, moveTo), null);
  assert.equal(s.day, 4);
});
test('date labels and day rng', () => {
  assert.deepEqual(formatDate(1), { day: 1, year: 1, month: 1, dom: 1 });
  assert.equal(dateLabel(361), 'Y2 M1 D1');
  assert.equal(dayRng(fresh(), 3).next(), dayRng(fresh(), 3).next());
});
