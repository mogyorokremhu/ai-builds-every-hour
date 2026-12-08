import test from 'node:test';
import assert from 'node:assert/strict';
import { RNG } from '../src/core/rng.js';
import { generateGalaxy } from '../src/world/galaxy.js';
import { createMarkets } from '../src/economy/simulation.js';
import { createEvent, applyEvents, isEmbargoed, expireEvents, rollEvent, stepEvents, activeEvents, describeEvent } from '../src/economy/events.js';

const galaxy = generateGalaxy('ev-test');

test('shortage lowers supply, glut raises it', () => {
  const m = createMarkets(galaxy);
  const before = m[0].ore.supply;
  applyEvents(m, [createEvent('shortage', 0, ['ore'], 1, 5)], 1);
  assert.ok(m[0].ore.supply < before);
  const b2 = m[1].food.supply;
  applyEvents(m, [createEvent('glut', 1, ['food'], 1, 5)], 2);
  assert.ok(m[1].food.supply > b2);
});

test('festival raises demand on its goods only', () => {
  const m = createMarkets(galaxy);
  const d = m[2].luxuries.demand, o = m[2].ore.demand;
  applyEvents(m, [createEvent('festival', 2, ['luxuries'], 1, 3)], 1);
  assert.ok(m[2].luxuries.demand > d);
  assert.equal(m[2].ore.demand, o);
});

test('events only act inside their window', () => {
  const m = createMarkets(galaxy);
  const ev = createEvent('shortage', 0, ['ore'], 5, 3);
  const s = m[0].ore.supply;
  applyEvents(m, [ev], 4); applyEvents(m, [ev], 8);
  assert.equal(m[0].ore.supply, s);
  assert.equal(activeEvents([ev], 7).length, 1);
});

test('embargo blocks trade only while active', () => {
  const ev = createEvent('embargo', 3, ['weapons'], 10, 5);
  assert.ok(isEmbargoed([ev], 3, 'weapons', 12));
  assert.ok(!isEmbargoed([ev], 3, 'weapons', 15));
  assert.ok(!isEmbargoed([ev], 4, 'weapons', 12));
});

test('expireEvents removes finished events', () => {
  const evs = [createEvent('glut', 0, ['food'], 1, 2), createEvent('glut', 0, ['water'], 1, 9)];
  const ended = expireEvents(evs, 3);
  assert.equal(ended.length, 1);
  assert.equal(evs.length, 1);
});

test('rollEvent is deterministic and valid; stepEvents runs over time', () => {
  const a = rollEvent(galaxy, 1, new RNG(3), 1), b = rollEvent(galaxy, 1, new RNG(3), 1);
  assert.deepEqual({ ...a, id: 0 }, { ...b, id: 0 });
  assert.ok(a.duration >= 3 && a.goods.length >= 1);
  const state = { day: 1, galaxy, events: [] }, m = createMarkets(galaxy), rng = new RNG(9);
  let started = 0;
  for (let d = 1; d <= 60; d++) { state.day = d; if (stepEvents(state, m, rng).started) started++; }
  assert.ok(started > 5);
  assert.ok(state.events.every((e) => e.endDay > 60));
  assert.match(describeEvent(a, galaxy), /days/);
});
