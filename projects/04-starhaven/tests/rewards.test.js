import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame } from '../src/core/state.js';
import { ensureShip } from '../src/ship/overview.js';
import { MODULES, SHOP_MODULES, RARE_MODULES, getModule } from '../src/ship/modules.js';
import { standingBonusPct, rollModuleDrop, grantModule, installFromVault, settleBonus, STORY_MODULES, DROP_CHANCE } from '../src/missions/rewards.js';

test('rare modules are flagged and kept out of the shop', () => {
  assert.equal(RARE_MODULES.length, 4);
  assert.equal(SHOP_MODULES.length + RARE_MODULES.length, MODULES.length);
  assert.ok(SHOP_MODULES.every((m) => !m.rare));
  for (const id of Object.values(STORY_MODULES)) assert.ok(getModule(id).rare);
});

test('standing bonus scales from 0 to 25%', () => {
  assert.equal(standingBonusPct(-50), 0);
  assert.equal(standingBonusPct(9), 0);
  assert.equal(standingBonusPct(50), 0.13);
  assert.equal(standingBonusPct(100), 0.25);
});

test('drops are deterministic and never happen on easy', () => {
  const s = newGame('rw1');
  assert.equal(rollModuleDrop(s, { id: 'x', difficulty: 'easy' }), null);
  const a = rollModuleDrop(s, { id: 'abc', difficulty: 'deadly' });
  assert.equal(a, rollModuleDrop(s, { id: 'abc', difficulty: 'deadly' }));
  let hits = 0;
  for (let i = 0; i < 400; i++) if (rollModuleDrop(s, { id: 'c' + i, difficulty: 'deadly' })) hits++;
  assert.ok(Math.abs(hits / 400 - DROP_CHANCE.deadly) < 0.1, `hits ${hits}`);
});

test('grantModule installs when it fits, else vaults; vault installs later', () => {
  const s = newGame('rw2');
  const ship = ensureShip(s.player);
  const free = () => ship.modules.length;
  const r = grantModule(s, 'void-pod');
  assert.equal(r.where, 'installed');
  ship.modules.push('cargo-pod'); // two cargo modules now -> type cap reached
  const r2 = grantModule(s, 'void-pod');
  assert.equal(r2.where, 'vault');
  assert.deepEqual(s.player.vault, ['void-pod']);
  assert.equal(installFromVault(s, 'void-pod').ok, false);
  assert.equal(installFromVault(s, 'nothing').reason, 'not in vault');
  assert.ok(free() >= 2);
});

test('settleBonus pays a friendly-issuer bonus', () => {
  const s = newGame('rw3');
  ensureShip(s.player);
  const f = s.galaxy.factions[0].id;
  s.player.rep = { ...s.player.rep, [f]: 100 };
  const before = s.player.credits;
  const b = settleBonus(s, { id: 'k', issuer: f, reward: 400, difficulty: 'easy' });
  assert.equal(b.credits, 100);
  assert.equal(s.player.credits, before + 100);
  assert.equal(b.module, null);
});
