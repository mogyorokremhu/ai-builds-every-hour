import test from 'node:test';
import assert from 'node:assert/strict';
import { createShip } from '../src/ship/hulls.js';
import { RNG } from '../src/core/rng.js';
import { salvageValue, bountyFor, rollLoot, collectVictory, buyInsurance, insurancePremium, handleDeath,
  resolveOutcome, PAYOUT_RATE } from '../src/combat/aftermath.js';

const foe = () => ({ ...createShip('freighter'), modules: ['pulse-laser', 'deflector', 'rail-cannon'], hold: { ore: 40, food: 10 } });
const me = (credits = 10000) => ({ credits, ship: { ...createShip('corvette'), modules: ['pulse-laser'] } });

test('salvage and bounty scale with the hull', () => {
  assert.ok(salvageValue('frigate') > salvageValue('skiff'));
  assert.equal(bountyFor('skiff', { lawful: true }), 0);
  assert.equal(bountyFor('freighter', { wanted: true }), 2 * bountyFor('freighter'));
});

test('loot is deterministic per seed and never exceeds the enemy cargo', () => {
  const a = rollLoot(foe(), new RNG(5)), b = rollLoot(foe(), new RNG(5));
  assert.deepEqual(a, b);
  assert.ok((a.cargo.ore || 0) <= 20);
  for (const m of a.modules) assert.ok(foe().modules.includes(m));
});

test('victory pays credits and respects hold capacity', () => {
  const p = me();
  p.ship.hold = { ore: 18 }; // corvette cargo 40, ore volume 2 -> 4 free
  const before = p.credits;
  const r = collectVictory(p, foe(), new RNG(2), { wanted: true });
  assert.equal(p.credits, before + r.credits);
  assert.ok(r.credits >= r.scrap + r.bounty);
  const used = Object.entries(p.ship.hold).reduce((s, [id, q]) => s + q * (id === 'ore' ? 2 : 1), 0);
  assert.ok(used <= 40);
});

test('modules without a free slot are sold for scrap', () => {
  const p = me();
  p.ship.modules = ['pulse-laser', 'pulse-laser', 'deflector', 'deflector']; // corvette has 4 slots
  let sold = 0;
  for (let s = 1; s < 30; s++) sold += collectVictory({ ...p, ship: { ...p.ship, modules: [...p.ship.modules], hold: {} } }, foe(), new RNG(s)).modulesSold.length;
  assert.ok(sold > 0);
});

test('insurance pays out and replaces the ship', () => {
  const p = me();
  const cost = buyInsurance(p);
  assert.equal(cost, insurancePremium(me().ship));
  assert.throws(() => buyInsurance(p), /already/);
  const value = p.insured.value, credits = p.credits;
  const r = handleDeath(p, createShip);
  assert.ok(r.wasInsured);
  assert.equal(p.credits, credits + Math.round(value * PAYOUT_RATE));
  assert.equal(p.ship.hull, 'skiff');
  assert.equal(p.insured, null);
});

test('uninsured death costs half the credits', () => {
  const p = me(8001);
  const r = handleDeath(p, createShip);
  assert.equal(r.creditsLost, 4000);
  assert.equal(p.credits, 4001);
  assert.deepEqual(p.ship.modules, []);
});

test('outcomes map to aftermath kinds', () => {
  assert.equal(resolveOutcome({ outcome: 'victory' }), 'loot');
  assert.equal(resolveOutcome({ outcome: 'defeat' }), 'death');
  assert.equal(resolveOutcome({ outcome: 'truce' }), 'none');
});

test('broke players cannot buy insurance', () => {
  assert.throws(() => buyInsurance(me(1)), /credits/);
});
