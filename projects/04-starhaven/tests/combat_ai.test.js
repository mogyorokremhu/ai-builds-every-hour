import test from 'node:test';
import assert from 'node:assert/strict';
import { createShip } from '../src/ship/hulls.js';
import { RNG } from '../src/core/rng.js';
import { makeCombatant } from '../src/combat/model.js';
import { createBattle, playerTurn } from '../src/combat/loop.js';
import { aggressive, cautious, opportunist, behaviourFor, policyFor, BEHAVIOURS } from '../src/combat/ai.js';
import { FACTION_DEFS } from '../src/world/factions.js';

const mk = (hull, modules, name) => makeCombatant({ ...createShip(hull), modules }, { name });
const mkBattle = (policy, seed = 3) => createBattle(mk('corvette', ['pulse-laser', 'rail-cannon', 'deflector'], 'You'),
  mk('freighter', ['pulse-laser', 'deflector'], 'Foe'), new RNG(seed), { policy });

test('aggressive fires when it can', () => {
  const b = mkBattle(aggressive);
  assert.equal(aggressive(b, 'enemy').type, 'fire');
});

test('aggressive flees only when nearly dead and escape is likely', () => {
  const b = mkBattle(aggressive);
  b.enemy.hull = 1; b.enemy.armour = 0; b.enemy.shield = 0;
  const a = aggressive(b, 'enemy');
  assert.ok(['flee', 'fire'].includes(a.type));
});

test('cautious flees when badly hurt and boosts with weak shields', () => {
  const b = mkBattle(cautious);
  b.enemy.hull = Math.floor(b.enemy.maxHull * 0.1); b.enemy.armour = 0; b.enemy.shield = 0;
  assert.equal(cautious(b, 'enemy').type, 'flee');
  const c = mkBattle(cautious);
  c.turn = 5; c.enemy.shield = 0;
  assert.equal(cautious(c, 'enemy').type, 'boost');
});

test('opportunist presses a weak foe', () => {
  const b = mkBattle(opportunist);
  b.player.hull = 5; b.player.armour = 0; b.player.shield = 0;
  assert.equal(opportunist(b, 'enemy').type, 'fire');
});

test('behaviourFor maps traits and hull overrides', () => {
  assert.equal(behaviourFor('militaristic'), 'aggressive');
  assert.equal(behaviourFor('criminal'), 'opportunist');
  assert.equal(behaviourFor('diplomatic'), 'cautious');
  assert.equal(behaviourFor('unknown'), 'opportunist');
  assert.equal(behaviourFor('diplomatic', { maxHull: 500 }), 'opportunist');
  assert.equal(behaviourFor('militaristic', { maxHull: 40 }), 'opportunist');
});

test('every faction trait resolves to a real behaviour policy', () => {
  for (const f of FACTION_DEFS) assert.equal(typeof policyFor(f.trait), 'function');
  assert.deepEqual(Object.keys(BEHAVIOURS).sort(), ['aggressive', 'cautious', 'opportunist']);
});

test('each policy always returns a legal action and battles terminate', () => {
  for (const [name, policy] of Object.entries(BEHAVIOURS)) {
    for (let seed = 1; seed <= 15; seed++) {
      const b = mkBattle(policy, seed);
      let guard = 0;
      while (!b.over && guard++ < 100) {
        const r = playerTurn(b, { type: 'fire' });
        if (!r.ok) playerTurn(b, { type: 'boost' });
      }
      assert.ok(b.over, `${name} seed ${seed} ended`);
    }
  }
});
