import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame } from '../src/core/state.js';
import { createMarkets } from '../src/economy/simulation.js';
import { ensureTradeState, buy, sell, sparkline, ledgerSummary, recordPrice, tradeRows, HISTORY_MAX } from '../src/economy/trade.js';

const fresh = () => { const s = newGame('t'); ensureTradeState(s, createMarkets(s.galaxy)); return s; };

test('buy reduces credits, adds cargo, raises stock impact', () => {
  const s = fresh(), c0 = s.player.credits, sup = s.markets[s.player.location].food.supply;
  const r = buy(s, 'food', 5);
  assert.ok(r.ok); assert.equal(s.player.credits, c0 - r.total);
  assert.equal(s.player.cargo.food.qty, 5);
  assert.ok(s.markets[s.player.location].food.supply < sup);
});
test('buy rejects bad qty and insufficient credits', () => {
  const s = fresh();
  assert.equal(buy(s, 'food', 0).ok, false);
  s.player.credits = 0;
  assert.equal(buy(s, 'food', 3).reason, 'not enough credits');
  assert.deepEqual(s.player.cargo, {});
});
test('sell needs cargo and records profit', () => {
  const s = fresh();
  assert.equal(sell(s, 'food', 1).ok, false);
  buy(s, 'food', 4);
  const r = sell(s, 'food', 4);
  assert.ok(r.ok); assert.ok(r.profit <= 0, 'round trip in one market loses to the spread');
  assert.equal(s.player.cargo.food, undefined);
  assert.equal(s.player.ledger.length, 2);
});
test('average cost across two buys', () => {
  const s = fresh();
  buy(s, 'ore', 2); buy(s, 'ore', 2);
  assert.equal(s.player.cargo.ore.qty, 4);
  assert.ok(s.player.cargo.ore.avgCost > 0);
});
test('sparkline and history cap', () => {
  assert.equal(sparkline([1, 2, 3]).length, 3);
  assert.equal(sparkline([]), '');
  assert.equal(sparkline([5, 5]), '▄▄');
  const s = fresh();
  for (let i = 0; i < HISTORY_MAX + 5; i++) recordPrice(s, 0, 'food', i);
  assert.equal(s.priceHistory['0:food'].length, HISTORY_MAX);
});
test('ledger summary and rows', () => {
  const s = fresh(); buy(s, 'water', 3); sell(s, 'water', 3);
  const sum = ledgerSummary(s.player.ledger);
  assert.equal(sum.trades, 2); assert.ok(sum.best);
  assert.ok(tradeRows(s).length >= 12);
});
test('trade state survives JSON round trip', () => {
  const s = fresh(); buy(s, 'food', 2);
  const back = JSON.parse(JSON.stringify(s));
  assert.equal(back.player.cargo.food.qty, 2);
});
