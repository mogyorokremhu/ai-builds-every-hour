import test from 'node:test';
import assert from 'node:assert/strict';
import { shipOverview, installOptions, bar, ensureShip } from '../src/ship/overview.js';
import { createShip } from '../src/ship/hulls.js';
import { MODULES } from '../src/ship/modules.js';
import { buyModule, sellModule } from '../src/ship/shipyard.js';
import { addCargo } from '../src/ship/hold.js';
import { GOODS } from '../src/economy/goods.js';

test('ensureShip gives old saves a starter skiff', () => {
  const p = { credits: 1 };
  assert.equal(ensureShip(p).hull, 'skiff');
  assert.equal(ensureShip(p), p.ship);
});
test('overview reflects cargo pods in capacity', () => {
  const p = { credits: 50000, ship: createShip('courier') };
  assert.equal(shipOverview(p.ship).cargo.capacity, 35);
  buyModule(p, 'cargo-pod');
  const o = shipOverview(p.ship);
  assert.equal(o.cargo.capacity, 50);
  assert.equal(o.slots.free, 1);
  assert.equal(o.modules[0].name, 'Cargo Pod');
});
test('module rules: slots and per-type cap shown as reasons', () => {
  const p = { credits: 1e6, ship: createShip('courier') };
  buyModule(p, 'cargo-pod'); buyModule(p, 'bulk-pod');
  assert.equal(installOptions(p.ship, MODULES).every((m) => !m.ok && m.reason === 'no free slot'), true);
  const q = { credits: 1e6, ship: createShip('freighter') };
  buyModule(q, 'ion-drive'); buyModule(q, 'plasma-drive');
  const o = installOptions(q.ship, MODULES);
  assert.match(o.find((m) => m.id === 'ion-drive').reason, /max 2 engine/);
  assert.equal(o.find((m) => m.id === 'cargo-pod').ok, true);
});
test('cannot sell a pod that leaves the hold over capacity', () => {
  const p = { credits: 50000, ship: createShip('skiff') };
  buyModule(p, 'bulk-pod');
  addCargo(p.ship, GOODS[0].id, 50, 40); // 20 hull + 40 pod = 60 capacity
  assert.throws(() => sellModule(p, 'bulk-pod'), /too full/);
  p.ship.hold = {};
  assert.doesNotThrow(() => sellModule(p, 'bulk-pod'));
  assert.equal(shipOverview(p.ship).cargo.capacity, 20);
});
test('bar renders and clamps', () => {
  assert.equal(bar(5, 10), '[#####-----] 50%');
  assert.equal(bar(20, 10), '[##########] 100%');
  assert.equal(bar(1, 0), '[----------] 0%');
});
