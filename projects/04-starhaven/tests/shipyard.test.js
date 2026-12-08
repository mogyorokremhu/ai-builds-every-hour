import test from 'node:test';
import assert from 'node:assert/strict';
import { MODULES, MODULE_TYPES, getModule, moduleStats, modulesOfType } from '../src/ship/modules.js';
import { buyModule, sellModule, buyHull, tradeInValue, slotsFree, canInstall } from '../src/ship/shipyard.js';
import { createShip } from '../src/ship/hulls.js';
import { addCargo } from '../src/ship/hold.js';

const player = (hull, credits) => ({ credits, ship: createShip(hull) });

test('catalogue covers every type with unique ids', () => {
  assert.equal(new Set(MODULES.map((m) => m.id)).size, MODULES.length);
  for (const t of MODULE_TYPES) assert.ok(modulesOfType(t).length >= 2, t);
  assert.throws(() => getModule('x'));
});
test('buy module spends credits, fills slot, adds stats', () => {
  const p = player('courier', 20000);
  buyModule(p, 'deflector');
  assert.equal(p.credits, 15000);
  assert.equal(slotsFree(p.ship), 1);
  assert.equal(moduleStats(p.ship).shield, 40);
});
test('slot and per-type limits', () => {
  const p = player('skiff', 99999);
  buyModule(p, 'cargo-pod');
  assert.throws(() => buyModule(p, 'deflector'), /no free slot/);
  const f = player('freighter', 99999);
  buyModule(f, 'pulse-laser'); buyModule(f, 'pulse-laser');
  assert.equal(canInstall(f.ship, 'rail-cannon').ok, false);
  assert.throws(() => buyModule(player('skiff', 1), 'cargo-pod'), /credits/);
});
test('fuel efficiency is capped', () => {
  const s = createShip('frigate');
  s.modules = ['plasma-drive', 'plasma-drive', 'plasma-drive'];
  assert.equal(moduleStats(s).fuelEff, 0.5);
});
test('sell module refunds half; cannot drop pod under a full hold', () => {
  const p = player('skiff', 10000);
  buyModule(p, 'cargo-pod');
  sellModule(p, 'cargo-pod');
  assert.equal(p.credits, 10000 - 3500 + 1750);
  buyModule(p, 'cargo-pod');
  addCargo(p.ship, 'food', 25, 15);
  assert.throws(() => sellModule(p, 'cargo-pod'), /too full/);
  assert.throws(() => sellModule(p, 'bulk-pod'), /not installed/);
});
test('hull trade-in and cargo carry-over', () => {
  const p = player('skiff', 15000);
  addCargo(p.ship, 'food', 5);
  assert.equal(tradeInValue(p.ship), 3600);
  buyHull(p, 'courier');
  assert.equal(p.ship.hull, 'courier');
  assert.equal(p.credits, 15000 + 3600 - 18000);
  assert.equal(p.ship.hold.food, 5);
  assert.throws(() => buyHull(p, 'courier'), /already/);
  assert.throws(() => buyHull(p, 'leviathan'), /credits/);
});
