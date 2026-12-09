import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame } from '../src/core/state.js';
import { DIFFICULTIES, START_TYPES, normalizeSettings, startingCredits, modifier, describeSettings } from '../src/core/difficulty.js';

test('defaults are normal / trader with 1250 credits', () => {
  const s = newGame('d1');
  assert.deepEqual(s.settings, { difficulty: 'normal', start: 'trader' });
  assert.equal(s.player.credits, 1250);
});

test('invalid settings fall back to defaults', () => {
  assert.deepEqual(normalizeSettings({ difficulty: 'godmode', start: '__proto__' }), { difficulty: 'normal', start: 'trader' });
  assert.deepEqual(normalizeSettings(), { difficulty: 'normal', start: 'trader' });
});

test('start type grants skill points and fuel bonus', () => {
  const s = newGame('d2', { difficulty: 'hard', start: 'fugitive' });
  assert.equal(s.player.skillPoints, 2);
  assert.equal(s.player.startRep.law, -25);
  assert.equal(s.player.credits, startingCredits({ difficulty: 'hard', start: 'fugitive' }));
  assert.equal(newGame('d2', { start: 'explorer' }).player.fuelBonus, 1.5);
});

test('same seed gives same galaxy regardless of difficulty', () => {
  const a = newGame('same', { difficulty: 'easy' });
  const b = newGame('same', { difficulty: 'ironman', start: 'explorer' });
  assert.deepEqual(a.galaxy, b.galaxy);
  assert.equal(a.player.location, b.player.location);
});

test('difficulty is monotonic: harder means tougher pirates and cheaper start', () => {
  const order = ['easy', 'normal', 'hard', 'ironman'];
  for (let i = 1; i < order.length; i++) {
    assert.ok(DIFFICULTIES[order[i]].pirateDamage > DIFFICULTIES[order[i - 1]].pirateDamage);
    assert.ok(DIFFICULTIES[order[i]].startCredits < DIFFICULTIES[order[i - 1]].startCredits);
  }
  assert.equal(DIFFICULTIES.ironman.permadeath, true);
});

test('modifier lookup tolerates old saves and describe lists permadeath', () => {
  assert.equal(modifier({}, 'rewardMult'), 1);
  assert.equal(modifier(newGame('d3', { difficulty: 'easy' }), 'xpMult'), 1.25);
  assert.match(describeSettings({ difficulty: 'ironman' }).join('\n'), /Permadeath/);
  assert.ok(Object.keys(START_TYPES).length === 3);
});

test('explicit credits override still works', () => {
  assert.equal(newGame('d4', { credits: 77 }).player.credits, 77);
});
