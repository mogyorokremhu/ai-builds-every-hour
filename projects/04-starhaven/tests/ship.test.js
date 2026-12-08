import test from 'node:test';
import assert from 'node:assert/strict';
import { HULLS, getHull, createShip, affordableHulls } from '../src/ship/hulls.js';
import { addCargo, removeCargo, usedVolume, maxFit, illegalCargo, hasContraband, fillRatio } from '../src/ship/hold.js';

test('at least 6 hulls with unique ids and sane stats', () => {
  assert.ok(HULLS.length >= 6);
  assert.equal(new Set(HULLS.map((h) => h.id)).size, HULLS.length);
  for (const h of HULLS) assert.ok(h.cargo > 0 && h.fuel > 0 && h.armour > 0 && h.slots >= 1 && h.price > 0);
});
test('unknown hull throws; affordable filter works', () => {
  assert.throws(() => getHull('nope'));
  assert.deepEqual(affordableHulls(7000).map((h) => h.id), ['skiff']);
  assert.ok(affordableHulls(7000, 12000).some((h) => h.id === 'courier'));
});
test('createShip starts full of fuel and empty', () => {
  const s = createShip('courier');
  assert.equal(s.fuel, 60);
  assert.equal(usedVolume(s.hold), 0);
});
test('capacity counts volume, not units', () => {
  const s = createShip('skiff'); // 20 volume
  addCargo(s, 'ore', 8);          // 16
  assert.equal(usedVolume(s.hold), 16);
  assert.equal(maxFit(s, 'ore'), 2);
  assert.equal(maxFit(s, 'food'), 4);
  assert.throws(() => addCargo(s, 'ore', 3), /space/);
  addCargo(s, 'food', 4);
  assert.equal(fillRatio(s), 1);
});
test('extra capacity from pods extends the hold', () => {
  const s = createShip('skiff');
  assert.equal(maxFit(s, 'food', 10), 30);
});
test('removeCargo validates and deletes empty entries', () => {
  const s = createShip('freighter');
  addCargo(s, 'food', 5);
  assert.throws(() => removeCargo(s, 'food', 6));
  assert.throws(() => removeCargo(s, 'food', 0));
  removeCargo(s, 'food', 5);
  assert.deepEqual(s.hold, {});
});
test('contraband is flagged', () => {
  const s = createShip('freighter');
  addCargo(s, 'food', 2);
  assert.equal(hasContraband(s), false);
  addCargo(s, 'nanites', 3);
  assert.deepEqual(illegalCargo(s).map((c) => [c.id, c.qty]), [['nanites', 3]]);
});
