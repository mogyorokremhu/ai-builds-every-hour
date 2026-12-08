import test from 'node:test';
import assert from 'node:assert/strict';
import { GOODS, getGood, isIllegal, isLegalFor, goodsByCategory } from '../src/economy/goods.js';
import { createMarket, systemFlows, scarcity } from '../src/economy/market.js';
import { generateGalaxy } from '../src/world/galaxy.js';

test('catalogue has 12+ unique goods with sane fields', () => {
  assert.ok(GOODS.length >= 12);
  assert.equal(new Set(GOODS.map((g) => g.id)).size, GOODS.length);
  for (const g of GOODS) {
    assert.ok(g.base > 0 && g.volume >= 1);
    assert.ok(['legal', 'restricted', 'contraband'].includes(g.legality));
  }
  assert.ok(goodsByCategory('black').length >= 2);
});

test('legality rules', () => {
  assert.equal(isIllegal('nanites'), true);
  assert.equal(isIllegal('food'), false);
  assert.equal(isLegalFor('weapons', ['weapons']), false);
  assert.equal(isLegalFor('weapons', []), true);
  assert.equal(isLegalFor('slaves', []), false);
  assert.throws(() => getGood('nope'));
});

test('refinery produces fuel and market reflects it', () => {
  const sys = { stations: [{ kind: 'refinery' }], planets: [{ kind: 'rocky' }] };
  assert.equal(systemFlows(sys).fuel, 3);
  const m = createMarket(sys);
  assert.ok(scarcity(m.fuel) < 1, 'fuel is cheap at a refinery');
  assert.ok(scarcity(m.ore) > 1, 'ore is scarce at a refinery');
});

test('markets exist for every good in every generated system', () => {
  const g = generateGalaxy(11);
  for (const s of g.systems) {
    const m = createMarket(s);
    for (const good of GOODS) assert.ok(m[good.id].supply >= 5 && m[good.id].demand >= 5);
  }
});
