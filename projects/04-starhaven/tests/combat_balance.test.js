import test from 'node:test';
import assert from 'node:assert/strict';
import { createShip } from '../src/ship/hulls.js';
import { RNG } from '../src/core/rng.js';
import { makeCombatant } from '../src/combat/model.js';
import { createBattle, playerTurn, MAX_TURNS } from '../src/combat/loop.js';
import { aggressive, cautious, opportunist } from '../src/combat/ai.js';

// Template ships: the loadouts a player or NPC would plausibly fly.
const TEMPLATES = {
  skiff:     { hull: 'skiff',     modules: ['pulse-laser'] },
  courier:   { hull: 'courier',   modules: ['pulse-laser', 'deflector'] },
  freighter: { hull: 'freighter', modules: ['pulse-laser', 'deflector', 'cargo-pod'] },
  corvette:  { hull: 'corvette',  modules: ['pulse-laser', 'rail-cannon', 'deflector', 'missile-rack'] },
  frigate:   { hull: 'frigate',   modules: ['rail-cannon', 'rail-cannon', 'missile-rack', 'bulwark', 'deflector'] },
};
const mk = (key) => makeCombatant({ ...createShip(TEMPLATES[key].hull), modules: [...TEMPLATES[key].modules] }, { name: key });

/** Run one fight to the end; `pPolicy` drives the player side, `ePolicy` the enemy. */
function fight(a, b, seed, pPolicy = aggressive, ePolicy = aggressive) {
  const battle = createBattle(mk(a), mk(b), new RNG(seed), { policy: ePolicy });
  let guard = 0;
  while (!battle.over && guard++ < MAX_TURNS + 5) playerTurn(battle, pPolicy(battle, 'player'));
  return battle;
}

/** Win/loss/other tally over `n` seeded fights. */
function tally(a, b, n = 200, pPolicy, ePolicy) {
  const t = { win: 0, loss: 0, other: 0, turns: 0 };
  for (let s = 1; s <= n; s++) {
    const r = fight(a, b, s * 7919, pPolicy, ePolicy);
    if (r.outcome === 'victory') t.win++; else if (r.outcome === 'defeat') t.loss++; else t.other++;
    t.turns += r.turn;
  }
  t.rate = t.win / Math.max(1, t.win + t.loss);
  t.avgTurns = t.turns / n;
  return t;
}

test('every fight terminates within the turn cap', () => {
  for (const a of Object.keys(TEMPLATES)) for (const b of Object.keys(TEMPLATES)) {
    for (let s = 1; s <= 5; s++) {
      const r = fight(a, b, s);
      assert.ok(r.over, `${a} vs ${b} seed ${s} did not finish`);
      assert.ok(r.turn <= MAX_TURNS);
    }
  }
});

test('mirror matches are fair (no side wins more than ~65% of decisive fights)', () => {
  for (const k of Object.keys(TEMPLATES)) {
    const t = tally(k, k);
    if (t.win + t.loss < 20) continue; // mostly truces/stalemates is fine
    assert.ok(t.rate > 0.35 && t.rate < 0.65, `${k} mirror win rate ${t.rate.toFixed(2)}`);
  }
});

test('heavier warships beat lighter ones more often than not', () => {
  assert.ok(tally('frigate', 'courier').rate > 0.6);
  assert.ok(tally('corvette', 'skiff').rate > 0.6);
  assert.ok(tally('frigate', 'freighter').rate > 0.55);
});

test('the underdog is never hopeless or the favourite guaranteed (sane bounds)', () => {
  const pairs = [['skiff', 'courier'], ['courier', 'freighter'], ['freighter', 'corvette'], ['corvette', 'frigate']];
  for (const [a, b] of pairs) {
    const t = tally(a, b);
    assert.ok(t.win + t.loss > 0, `${a} vs ${b}: no decisive fights`);
    assert.ok(t.rate < 0.97, `${a} vs ${b} too favourable: ${t.rate.toFixed(2)}`);
  }
});

test('fights last a readable number of turns on average', () => {
  for (const [a, b] of [['corvette', 'corvette'], ['frigate', 'corvette'], ['courier', 'freighter']]) {
    const t = tally(a, b, 60);
    assert.ok(t.avgTurns >= 2 && t.avgTurns < MAX_TURNS, `${a} vs ${b} avg ${t.avgTurns}`);
  }
});

test('stalemates are rare for aggressive mirror fights', () => {
  const t = tally('corvette', 'corvette', 100);
  assert.ok(t.other / 100 < 0.5, `other outcomes ${t.other}`);
});

test('a cautious enemy flees or loses rather than out-trading an aggressive frigate', () => {
  const t = tally('frigate', 'corvette', 100, aggressive, cautious);
  assert.ok(t.win + t.other > t.loss, `win ${t.win} other ${t.other} loss ${t.loss}`);
});

test('behaviours differ measurably: opportunist vs cautious outcomes are not identical', () => {
  const a = tally('corvette', 'corvette', 80, aggressive, opportunist);
  const b = tally('corvette', 'corvette', 80, aggressive, cautious);
  assert.notDeepEqual([a.win, a.loss, a.other], [b.win, b.loss, b.other]);
});

test('flee chance does not depend on who has already spent energy this turn', async () => {
  const { fleeChance } = await import('../src/combat/loop.js');
  const a = mk('corvette'), b = mk('corvette');
  const before = fleeChance(a, b);
  b.energy = 0; // the other side acted first and is drained
  assert.equal(fleeChance(a, b), before);
});
