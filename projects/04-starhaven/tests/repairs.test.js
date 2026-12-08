import test from 'node:test';
import assert from 'node:assert/strict';
import { fuelPrice, repairPrice, refuel, repair, refuelCost, repairCost, localRoll, cheapest, damage } from '../src/ship/repairs.js';
import { createShip } from '../src/ship/hulls.js';

const sys = (id, stationKind = 'trade hub', faction = null) => ({ id, stationKind, faction });
const player = (credits) => ({ credits, ship: createShip('courier') });

test('local roll is deterministic and in range', () => {
  assert.equal(localRoll('s1'), localRoll('s1'));
  for (let i = 0; i < 50; i++) { const r = localRoll(i); assert.ok(r >= 0 && r < 1); }
});
test('prices vary by system, station kind and faction', () => {
  assert.notEqual(fuelPrice(sys(1)), fuelPrice(sys(2)));
  assert.ok(fuelPrice(sys(5, 'refinery')) < fuelPrice(sys(5, 'frontier dock')));
  assert.ok(repairPrice(sys(5, 'shipyard')) < repairPrice(sys(5, 'frontier dock')));
  assert.ok(fuelPrice(sys(5, 'trade hub', 'kharn')) > fuelPrice(sys(5, 'trade hub', 'guild')));
});
test('refuel to full and partial', () => {
  const p = player(10000); p.ship.fuel = 10;
  const s = sys(3);
  const quoted = refuelCost(p.ship, s);
  const r = refuel(p, s);
  assert.equal(p.ship.fuel, 60);
  assert.equal(r.cost, quoted);
  assert.equal(p.credits, 10000 - r.cost);
  assert.deepEqual(refuel(p, s), { units: 0, cost: 0 });
});
test('refuel with little credit buys what is affordable; none throws', () => {
  const p = player(50); p.ship.fuel = 0;
  const r = refuel(p, sys(3));
  assert.ok(r.units > 0 && r.units < 60 && p.credits >= 0);
  const q = player(0); q.ship.fuel = 0;
  assert.throws(() => refuel(q, sys(3)), /credits/);
});
test('repair restores armour, capped, and partial works', () => {
  const p = player(100000); p.ship.armour = 5;
  const s = sys(9, 'shipyard');
  assert.equal(damage(p.ship), 25);
  assert.ok(repairCost(p.ship, s, 10) < repairCost(p.ship, s));
  repair(p, s, 10);
  assert.equal(p.ship.armour, 15);
  repair(p, s);
  assert.equal(p.ship.armour, 30);
});
test('cheapest picks the lowest price', () => {
  const list = [sys(1, 'frontier dock'), sys(2, 'refinery'), sys(3, 'research lab')];
  const c = cheapest(list, 'fuel');
  for (const s of list) assert.ok(fuelPrice(c) <= fuelPrice(s));
});
