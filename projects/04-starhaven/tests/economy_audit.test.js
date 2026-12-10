import test from 'node:test';
import assert from 'node:assert/strict';
import { runAudit, isRunaway, bestHaul, DEFAULTS } from '../src/economy/audit.js';
import { generateGalaxy } from '../src/world/galaxy.js';
import { createMarkets } from '../src/economy/simulation.js';

test('audit is deterministic per seed', () => {
  const a = runAudit({ seed: 'd1', days: 120 });
  const b = runAudit({ seed: 'd1', days: 120 });
  assert.deepEqual(a, b);
});

test('1000-day bot makes modest profit with no runaway', () => {
  for (const seed of ['audit', 'alpha', 'beta']) {
    const r = runAudit({ seed });
    assert.ok(r.perDay > 0, `${seed} should profit`);
    assert.ok(r.perDay < 100, `${seed} profit/day ${r.perDay} too high`);
    assert.equal(isRunaway(r), false);
  }
});

test('bestHaul only proposes legal, profitable, in-range trades', () => {
  const g = generateGalaxy('haul'), m = createMarkets(g);
  const h = bestHaul(g, m, g.systems[0], { ...DEFAULTS });
  if (h) {
    assert.ok(h.units >= 1 && h.rate > 0 && h.days >= 1);
    assert.ok(!['slaves', 'nanites', 'weapons', 'stimulants'].includes(h.goodId));
  }
});

test('isRunaway flags a compounding economy', () => {
  assert.equal(isRunaway({ quarters: [10, 20, 40, 80] }), true);
  assert.equal(isRunaway({ quarters: [10, 10, 11, 10] }), false);
});
