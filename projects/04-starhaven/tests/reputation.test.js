import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame } from '../src/core/state.js';
import { standingFor, changeRep, getStanding, decayReputation, ensureReputation, STANDINGS } from '../src/factions/reputation.js';
import { canDock, dockingFee, buyPriceMultiplier, sellPriceMultiplier, patrolAttackChance, describeEffects } from '../src/factions/standing.js';

test('standing boundaries', () => {
  assert.equal(standingFor(-100).id, 'hunted');
  assert.equal(standingFor(-75).id, 'hostile');
  assert.equal(standingFor(-11).id, 'unfriendly');
  assert.equal(standingFor(0).id, 'neutral');
  assert.equal(standingFor(15).id, 'friendly');
  assert.equal(standingFor(100).id, 'allied');
  assert.equal(standingFor(999).id, 'allied');
  assert.equal(STANDINGS.length, 7);
});

test('new game gets neutral reputation with all five factions; changeRep clamps', () => {
  const s = newGame('rep');
  const rep = ensureReputation(s);
  assert.equal(Object.keys(rep).length, 5);
  assert.ok(Object.values(rep).every((v) => v === 0));
  const r = changeRep(s, 'terran', 250);
  assert.equal(r.after, 100);
  assert.equal(r.changed, 100);
  assert.equal(getStanding(s, 'terran').id, 'allied');
  assert.throws(() => changeRep(s, 'nobody', 1));
});

test('reputation survives JSON round trip and decays toward zero', () => {
  const s = newGame('rep2');
  changeRep(s, 'kharn', -50);
  changeRep(s, 'guild', 3);
  const copy = JSON.parse(JSON.stringify(s));
  assert.equal(copy.player.rep.kharn, -50);
  decayReputation(copy, 5);
  assert.equal(copy.player.rep.kharn, -45);
  assert.equal(copy.player.rep.guild, 0);
});

test('effects are monotonic in reputation', () => {
  let prevBuy = Infinity, prevAttack = Infinity;
  for (let rep = -100; rep <= 100; rep += 5) {
    const buy = buyPriceMultiplier(rep), atk = patrolAttackChance(rep);
    assert.ok(buy <= prevBuy && atk <= prevAttack);
    prevBuy = buy; prevAttack = atk;
  }
  assert.ok(sellPriceMultiplier(90) > 1 && sellPriceMultiplier(-90) < 1);
});

test('docking rights and contraband', () => {
  assert.equal(canDock(-75), true);
  assert.equal(canDock(-100), false);
  assert.equal(dockingFee(-100), null);
  assert.equal(dockingFee(50), 0);
  assert.ok(dockingFee(-50) > dockingFee(0));
  assert.ok(patrolAttackChance(0, { contraband: true }) > patrolAttackChance(0));
  assert.equal(describeEffects(-100).docking, 'Refused');
});
