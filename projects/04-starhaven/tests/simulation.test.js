import test from 'node:test';
import assert from 'node:assert/strict';
import { RNG } from '../src/core/rng.js';
import { generateGalaxy } from '../src/world/galaxy.js';
import { createMarkets, tickMarkets, tickMarket, applyTrade, deviation, equilibrium } from '../src/economy/simulation.js';
import { midPrice } from '../src/economy/pricing.js';

const galaxy = generateGalaxy('sim-test');
const snapshot = (m) => JSON.stringify(m);

test('createMarkets covers every system', () => {
  const m = createMarkets(galaxy);
  assert.equal(Object.keys(m).length, galaxy.systems.length);
});

test('ticks are deterministic for the same seed', () => {
  const a = tickMarkets(createMarkets(galaxy), 20, new RNG(5));
  const b = tickMarkets(createMarkets(galaxy), 20, new RNG(5));
  assert.equal(snapshot(a), snapshot(b));
});

test('stocks stay within bounds over a long run', () => {
  const m = tickMarkets(createMarkets(galaxy), 200, new RNG(9));
  for (const mk of Object.values(m)) for (const e of Object.values(mk)) {
    assert.ok(e.supply >= 5 && e.supply <= 1000 && e.demand >= 5 && e.demand <= 1000);
  }
});

test('market recovers after a player dumps goods', () => {
  const mk = createMarkets(galaxy)[galaxy.systems[0].id];
  const before = deviation(mk);
  applyTrade(mk.ore, 'sell', 300);
  const shocked = deviation(mk);
  assert.ok(shocked > before);
  const rng = new RNG(3);
  for (let i = 0; i < 60; i++) tickMarket(mk, rng);
  assert.ok(deviation(mk) < shocked / 2);
});

test('buying raises price, selling lowers it', () => {
  const mk = { ore: { supply: 100, demand: 100, flow: 0 } };
  const p0 = midPrice('ore', mk.ore);
  applyTrade(mk.ore, 'buy', 40);
  const p1 = midPrice('ore', mk.ore);
  assert.ok(p1 > p0);
  applyTrade(mk.ore, 'sell', 80);
  assert.ok(midPrice('ore', mk.ore) < p1);
});

test('cannot buy more than is in stock', () => {
  const e = { supply: 20, demand: 100, flow: 0 };
  assert.equal(applyTrade(e, 'buy', 500), 15);
  assert.equal(e.supply, 5);
  assert.equal(applyTrade(e, 'buy', 0), 0);
  assert.throws(() => applyTrade(e, 'swap', 1));
});

test('equilibrium reflects production flow', () => {
  assert.ok(equilibrium({ flow: 3 }).supply > equilibrium({ flow: -3 }).supply);
});
