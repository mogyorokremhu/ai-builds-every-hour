import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame } from '../src/core/state.js';
import { RNG } from '../src/core/rng.js';
import { buildJumpGraph } from '../src/world/jumps.js';
import { planRoute } from '../src/world/routes.js';
import { CONTRACT_TYPES, DIFFICULTIES, generateContract, rewardFor, deadlineFor } from '../src/missions/contracts.js';
import { boardFor, boardSize, windowOf, daysToRefresh, REFRESH_DAYS, MAX_BOARD } from '../src/missions/board.js';

const setup = (seed) => { const s = newGame(seed); return { s, g: buildJumpGraph(s.galaxy) }; };

test('every type generates a solvable contract with consistent fields', () => {
  const { s, g } = setup('ct1');
  const rng = new RNG('ct1');
  const from = s.player.location;
  for (const type of CONTRACT_TYPES) {
    let c = null;
    for (let i = 0; i < 20 && !c; i++) c = generateContract(s, g, from, rng, { type, difficulty: 'normal' });
    assert.ok(c, type);
    const route = planRoute(g, from, c.to, 'time');
    assert.ok(route, 'route exists');
    assert.equal(c.jumps, route.jumps);
    assert.ok(c.deadline >= c.travelDays, 'deadline covers travel');
    assert.ok(c.title.length > 5);
    assert.equal(c.status, 'offered');
  }
});

test('reward grows with jumps and difficulty; deadline shrinks with difficulty', () => {
  for (const t of CONTRACT_TYPES) {
    assert.ok(rewardFor(t, 4, 'normal') > rewardFor(t, 2, 'normal'));
    for (let i = 1; i < DIFFICULTIES.length; i++) {
      assert.ok(rewardFor(t, 3, DIFFICULTIES[i]) > rewardFor(t, 3, DIFFICULTIES[i - 1]));
      assert.ok(deadlineFor(t, 12, DIFFICULTIES[i]) <= deadlineFor(t, 12, DIFFICULTIES[i - 1]));
    }
  }
  assert.throws(() => rewardFor('nope', 1, 'easy'));
  assert.throws(() => rewardFor('courier', 1, 'nope'));
});

test('delivery contracts carry legal cargo only', () => {
  const { s, g } = setup('ct2');
  const rng = new RNG('ct2');
  for (let i = 0; i < 40; i++) {
    const c = generateContract(s, g, s.player.location, rng, { type: 'delivery' });
    if (c) { assert.ok(c.goodId && c.qty >= 2); assert.ok(!['slaves', 'nanites'].includes(c.goodId)); }
  }
});

test('boards are deterministic, sized by system, and refresh per window', () => {
  const { s } = setup('ct3');
  const withSt = s.galaxy.systems.filter((x) => x.stations.length);
  const without = s.galaxy.systems.find((x) => !x.stations.length);
  const sys = withSt[0];
  const a = boardFor(s, sys.id, 1), b = boardFor(s, sys.id, REFRESH_DAYS);
  assert.deepEqual(a, b);
  assert.ok(a.length > 0 && a.length <= Math.min(MAX_BOARD, boardSize(sys)));
  assert.notDeepEqual(a.map((c) => c.id), boardFor(s, sys.id, REFRESH_DAYS + 1).map((c) => c.id));
  if (without) assert.deepEqual(boardFor(s, without.id), []);
  assert.ok(a.every((c) => c.from === sys.id && c.offeredDay === 1));
  assert.equal(new Set(a.map((c) => c.id)).size, a.length);
});

test('window helpers and board size bounds', () => {
  assert.equal(windowOf(1), 0); assert.equal(windowOf(10), 0); assert.equal(windowOf(11), 1);
  assert.equal(daysToRefresh(1), 10); assert.equal(daysToRefresh(10), 1); assert.equal(daysToRefresh(11), 10);
  const { s } = setup('ct4');
  for (const sys of s.galaxy.systems) { const n = boardSize(sys); assert.ok(n === 0 || (n >= 3 && n <= MAX_BOARD)); }
});

test('boards across a whole galaxy: all contracts solvable and rewards sane', () => {
  const { s, g } = setup('ct5');
  for (const sys of s.galaxy.systems) {
    for (const c of boardFor(s, sys.id, 25)) {
      assert.ok(planRoute(g, c.from, c.to, 'time'));
      assert.ok(c.reward >= 100 && c.reward <= 5000, `reward ${c.reward}`);
      assert.ok(c.deadline >= 3);
    }
  }
});
