import test from 'node:test';
import assert from 'node:assert/strict';
import { createShip } from '../src/ship/hulls.js';
import { RNG } from '../src/core/rng.js';
import { makeCombatant, applyDamage, fireWeapon, hitChance, startTurn, isDestroyed, expectedDamage, WEAPON_PROFILES } from '../src/combat/model.js';
import { MODULES } from '../src/ship/modules.js';

const ship = (hull, modules) => ({ ...createShip(hull), modules });

test('every weapon module has a combat profile', () => {
  for (const m of MODULES.filter((m) => m.type === 'weapon')) assert.ok(WEAPON_PROFILES[m.id], m.id);
});

test('combatant is built from hull and modules', () => {
  const c = makeCombatant(ship('corvette', ['pulse-laser', 'deflector']));
  assert.equal(c.maxHull, 90);
  assert.equal(c.shield, 40);
  assert.equal(c.weapons.length, 1);
  assert.equal(c.weapons[0].damage, 12);
  assert.equal(c.energyMax, 6 + 4);
});

test('damage flows shield -> armour -> hull', () => {
  const t = makeCombatant(ship('skiff', ['deflector'])); // shield 40, armour 10, hull 20
  const w = { damage: 30, shieldMult: 1, armourMult: 1 };
  let r = applyDamage(t, w);
  assert.equal(r.shield, 30); assert.equal(t.shield, 10); assert.equal(t.hull, 20);
  r = applyDamage(t, w);          // 10 shield, then 20 into armour(10)+hull(10)
  assert.equal(t.shield, 0); assert.equal(t.armour, 0); assert.equal(t.hull, 10);
  assert.equal(r.total, 30);
});

test('damage types: kinetic weak vs shields, strong vs armour', () => {
  const mk = () => makeCombatant(ship('frigate', ['bulwark']));
  const a = mk(), b = mk();
  applyDamage(a, { damage: 30, shieldMult: 0.5, armourMult: 1.2 });
  applyDamage(b, { damage: 30, shieldMult: 1.0, armourMult: 0.6 });
  assert.ok(a.shield > b.shield, 'kinetic burns fewer shield points per damage');
});

test('boosted shields reduce damage; evading lowers hit chance', () => {
  const a = makeCombatant(ship('skiff', [])), b = makeCombatant(ship('skiff', []));
  b.boosted = true;
  const w = { damage: 10, shieldMult: 1, armourMult: 1 };
  applyDamage(a, w); applyDamage(b, w);
  assert.ok(b.armour > a.armour);
  const t = makeCombatant(ship('skiff', []));
  const before = hitChance(WEAPON_PROFILES['pulse-laser'], t);
  t.evading = true;
  assert.ok(hitChance(WEAPON_PROFILES['pulse-laser'], t) < before);
  assert.ok(hitChance({ accuracy: 5 }, t) <= 0.95 && hitChance({ accuracy: 0 }, t) >= 0.05);
});

test('energy budget limits firing and refills each turn', () => {
  const me = makeCombatant(ship('corvette', ['rail-cannon', 'rail-cannon', 'rail-cannon']));
  const foe = makeCombatant(ship('freighter', []));
  const rng = new RNG('energy');
  let fired = 0;
  for (let i = 0; i < 3; i++) if (fireWeapon(me, i, foe, rng).fired) fired++;
  assert.equal(fired, 2); // 10 energy, 4 each
  assert.equal(fireWeapon(me, 5, foe, rng).fired, false);
  startTurn(me);
  assert.equal(me.energy, me.energyMax);
});

test('shields regenerate at turn start and ships can be destroyed', () => {
  const c = makeCombatant(ship('skiff', ['deflector']));
  c.shield = 0; startTurn(c);
  assert.equal(c.shield, 6);
  c.hull = 0; assert.ok(isDestroyed(c));
});

test('observed hit rate matches hitChance; expectedDamage is positive', () => {
  const me = makeCombatant(ship('corvette', ['pulse-laser'])), foe = makeCombatant(ship('freighter', []));
  const rng = new RNG('hits'), N = 4000; let hits = 0;
  for (let i = 0; i < N; i++) { me.energy = 99; foe.hull = 1e9; if (fireWeapon(me, 0, foe, rng).hit) hits++; }
  assert.ok(Math.abs(hits / N - hitChance(me.weapons[0], foe)) < 0.03);
  assert.ok(expectedDamage(me, foe) > 0);
});
