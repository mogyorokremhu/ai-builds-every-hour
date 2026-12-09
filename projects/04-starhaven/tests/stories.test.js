import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame } from '../src/core/state.js';
import { ensureShip } from '../src/ship/overview.js';
import { GOODS } from '../src/economy/goods.js';
import {
  CHAINS, getChain, startChain, storyArrive, storyKill, currentStep, availableChains,
  planLocations, abandonChain, ensureStories,
} from '../src/missions/stories.js';

function game(seed) {
  const s = newGame(seed);
  ensureShip(s.player);
  const st = s.galaxy.systems.find((x) => x.stations && x.stations.length);
  s.player.location = st.id;
  return s;
}

test('three chains of 3-5 steps, valid kinds, goods exist, exactly one final step at the end', () => {
  assert.equal(CHAINS.length, 3);
  for (const c of CHAINS) {
    assert.ok(c.steps.length >= 3 && c.steps.length <= 5, c.id);
    c.steps.forEach((st, i) => {
      assert.ok(['goto', 'deliver', 'hunt'].includes(st.kind));
      assert.equal(!!st.final, i === c.steps.length - 1);
      if (st.kind === 'deliver') assert.ok(GOODS.some((g) => g.id === st.goodId), st.goodId);
      assert.ok(st.credits > 0);
    });
  }
});

test('planned locations are deterministic and reachable for many seeds', () => {
  for (const seed of ['a1', 'b2', 'c3', 'd4', 'e5']) {
    const s = game(seed);
    for (const c of CHAINS) {
      const l1 = planLocations(s, c, s.player.location);
      const l2 = planLocations(s, c, s.player.location);
      assert.ok(l1 && l1.length === c.steps.length);
      assert.deepEqual(l1, l2);
    }
  }
});

test('lost-signal chain runs to completion and pays out', () => {
  const s = game('story1');
  const before = s.player.credits;
  assert.ok(startChain(s, 'lost-signal').ok);
  const run = ensureStories(s).active[0];
  let guard = 0;
  while (ensureStories(s).active.length && guard++ < 10) {
    const { target } = currentStep(ensureStories(s).active[0]);
    storyArrive(s, target);
  }
  assert.deepEqual(ensureStories(s).done, ['lost-signal']);
  assert.equal(run.step, 4);
  const total = getChain('lost-signal').steps.reduce((a, x) => a + x.credits, 0);
  assert.equal(s.player.credits, before + total);
});

test('deliver steps need the cargo; hunt steps need a kill first', () => {
  const s = game('story2');
  startChain(s, 'ghost-fleet');
  const run = ensureStories(s).active[0];
  storyArrive(s, currentStep(run).target); // scout
  assert.equal(run.step, 1);
  assert.equal(storyArrive(s, currentStep(run).target).length, 0, 'no kill yet');
  assert.equal(storyKill(s, 'smuggler'), 0);
  assert.equal(storyKill(s, 'pirate raider'), 1);
  assert.equal(storyArrive(s, currentStep(run).target).length, 1);
  assert.equal(run.step, 2);
  // deliver step: cargo was loaded on entry; dump it and the hand-over must fail
  const ship = ensureShip(s.player);
  assert.equal(ship.hold.weapons, 3);
  delete ship.hold.weapons;
  assert.equal(storyArrive(s, currentStep(run).target).length, 0);
});

test('cannot start twice, finished chains are gone, abandon dumps cargo and allows restart', () => {
  const s = game('story3');
  assert.ok(startChain(s, 'the-long-haul').ok);
  assert.equal(startChain(s, 'the-long-haul').reason, 'already active');
  assert.ok(!availableChains(s).some((c) => c.id === 'the-long-haul'));
  const ship = ensureShip(s.player);
  assert.equal(ship.hold.food, 6);
  assert.ok(abandonChain(s, 'the-long-haul').ok);
  assert.equal(ship.hold.food || 0, 0);
  assert.ok(startChain(s, 'the-long-haul').ok);
  assert.equal(abandonChain(s, 'nope').ok, false);
});

test('story state survives a JSON round trip', () => {
  const s = game('story4');
  startChain(s, 'lost-signal');
  const copy = JSON.parse(JSON.stringify(ensureStories(s)));
  assert.deepEqual(copy, ensureStories(s));
});
