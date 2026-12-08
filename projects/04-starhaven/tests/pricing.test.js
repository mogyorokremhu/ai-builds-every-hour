import test from 'node:test';
import assert from 'node:assert/strict';
import { quote, midPrice, factionTax, buyCost, sellProceeds, MIN_MULT, MAX_MULT } from '../src/economy/pricing.js';
import { getGood } from '../src/economy/goods.js';

const even = { supply: 100, demand: 100 };

test('balanced market: mid equals base, bid < mid < ask', () => {
  const q = quote('ore', even, null);
  assert.equal(q.mid, getGood('ore').base);
  assert.ok(q.bid < q.mid && q.mid < q.ask);
});

test('scarcity raises price, glut lowers it, both clamped', () => {
  assert.ok(midPrice('food', { supply: 50, demand: 100 }) > midPrice('food', even));
  assert.ok(midPrice('food', { supply: 200, demand: 100 }) < midPrice('food', even));
  assert.equal(midPrice('food', { supply: 1, demand: 10000 }), getGood('food').base * MAX_MULT);
  assert.ok(Math.abs(midPrice('food', { supply: 10000, demand: 1 }) - getGood('food').base * MIN_MULT) < 1e-9);
});

test('faction taxes: Kharn dearer than Guild; void untaxed', () => {
  assert.ok(factionTax('kharn') > factionTax('guild'));
  assert.equal(factionTax('void'), 0);
  assert.ok(quote('alloys', even, 'kharn').ask > quote('alloys', even, 'guild').ask);
  assert.ok(quote('alloys', even, 'kharn').bid < quote('alloys', even, 'guild').bid);
});

test('contraband has black-market spread and ignores tax', () => {
  const a = quote('nanites', even, 'kharn');
  const b = quote('nanites', even, 'guild');
  assert.equal(a.ask, b.ask);
  assert.ok(a.black);
  const legal = quote('electron', even, 'void');
  assert.ok(a.ask / a.mid > legal.ask / legal.mid);
});

test('market impact: bulk buys cost more per unit; round trip loses money', () => {
  const one = buyCost('ore', even, 1);
  assert.ok(buyCost('ore', even, 40) > one * 40);
  assert.ok(sellProceeds('ore', even, 20, 'terran') < buyCost('ore', even, 20, 'terran'));
});
