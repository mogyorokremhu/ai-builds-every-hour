import test from 'node:test';
import assert from 'node:assert/strict';
import { createShip } from '../src/ship/hulls.js';
import { RNG } from '../src/core/rng.js';
import { makeCombatant } from '../src/combat/model.js';
import { createBattle, act, playerTurn, availableActions, fleeChance, MAX_TURNS } from '../src/combat/loop.js';

const mk = (hull, modules, name) => makeCombatant({ ...createShip(hull), modules }, { name });
const battle = (seed = 1, opts) => createBattle(mk('corvette', ['pulse-laser', 'rail-cannon', 'deflector'], 'You'),
  mk('freighter', ['pulse-laser', 'deflector'], 'Raider'), new RNG(seed), opts);

test('fire spends energy and reports hits', () => {
  const b = battle();
  const before = b.player.energy;
  const r = act(b, 'player', { type: 'fire' });
  assert.ok(r.ok && r.fired === 2);
  assert.equal(b.player.energy, before - 6);
  assert.ok(b.log.length === 1);
});

test('fire fails without energy', () => {
  const b = battle();
  b.player.energy = 0;
  assert.equal(act(b, 'player', { type: 'fire' }).ok, false);
});

test('boost and evade set stances and cost energy', () => {
  const b = battle();
  act(b, 'player', { type: 'boost' }); act(b, 'player', { type: 'evade' });
  assert.ok(b.player.boosted && b.player.evading);
  assert.equal(b.player.energy, b.player.energyMax - 3);
});

test('stances clear on the next turn', () => {
  const b = battle(3);
  playerTurn(b, { type: 'boost' });
  if (!b.over) assert.equal(b.player.boosted, false);
});

test('flee chance is clamped and rewards evasion', () => {
  const b = battle();
  const c = fleeChance(b.player, b.enemy);
  assert.ok(c >= 0.1 && c <= 0.9);
  b.player.evasion = 0.4; b.enemy.evasion = 0.05;
  assert.ok(fleeChance(b.player, b.enemy) > c);
});

test('successful flee ends the battle', () => {
  const b = battle();
  b.rng = { chance: () => true };
  playerTurn(b, { type: 'flee' });
  assert.equal(b.outcome, 'fled');
  assert.deepEqual(availableActions(b), []);
});

test('hail can end in a truce', () => {
  const b = battle(1, { hailAccept: 1 });
  playerTurn(b, { type: 'hail' });
  assert.equal(b.outcome, 'truce');
  const c = battle(1, { hailAccept: 0 });
  playerTurn(c, { type: 'hail' });
  assert.equal(c.over, false);
});

test('a fight always terminates with an outcome', () => {
  for (let s = 1; s <= 20; s++) {
    const b = battle(s);
    let n = 0;
    while (!b.over && n++ < MAX_TURNS + 5) playerTurn(b, { type: 'fire' });
    assert.ok(b.over, `seed ${s}`);
    assert.ok(['victory', 'defeat', 'stalemate'].includes(b.outcome));
  }
});

test('destroying the enemy yields victory', () => {
  const b = battle();
  b.enemy.hull = 1; b.enemy.shield = 0; b.enemy.armour = 0; b.enemy.evasion = 0;
  b.rng = { chance: () => true };
  playerTurn(b, { type: 'fire' });
  assert.equal(b.outcome, 'victory');
});

test('available actions track energy', () => {
  const b = battle();
  assert.ok(availableActions(b).includes('fire'));
  b.player.energy = 0;
  assert.deepEqual(availableActions(b), ['flee', 'hail']);
});
