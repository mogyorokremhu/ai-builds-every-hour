import test from 'node:test';
import assert from 'node:assert/strict';
import { makeRng, drawHand, updateCards, swapCard, allDone, renderHand, CARD_CATALOGUE } from '../src/challenge_cards.js';

const base = { bodyCount: 0, stackHeight: 0, maxSpeed: 0, awakeCount: 0, jointCount: 0, highestY: 0 };

test('same seed gives same hand, distinct cards', () => {
  const a = drawHand(7).hand.map((s) => s.card.id);
  const b = drawHand(7).hand.map((s) => s.card.id);
  assert.deepEqual(a, b);
  assert.equal(new Set(a).size, 3);
  assert.notEqual(makeRng(1)(), makeRng(2)());
});

test('instant cards complete and score', () => {
  const deck = drawHand(1, CARD_CATALOGUE.length);
  const done = updateCards(deck, { ...base, bodyCount: 25, stackHeight: 6, maxSpeed: 40, jointCount: 9, highestY: 20 }, 0.016);
  assert.deepEqual(done.sort(), ['crowd', 'high', 'linked', 'speed', 'tower']);
  assert.equal(deck.score, 1 + 2 + 2 + 1 + 2);
});

test('hold cards need sustained time and reset when broken', () => {
  const deck = drawHand(1, CARD_CATALOGUE.length);
  const calm = { ...base, bodyCount: 5, awakeCount: 0 };
  for (let i = 0; i < 100; i++) updateCards(deck, calm, 0.02); // 2 s
  updateCards(deck, { ...calm, awakeCount: 2 }, 0.02); // broken
  const zen = deck.hand.find((s) => s.card.id === 'still');
  assert.equal(zen.progress, 0);
  let finished = [];
  for (let i = 0; i < 160; i++) finished = finished.concat(updateCards(deck, calm, 0.02));
  assert.ok(finished.includes('still'));
});

test('swap replaces unfinished card and costs a point', () => {
  const deck = drawHand(3);
  deck.score = 2;
  const before = deck.hand[0].card.id;
  assert.equal(swapCard(deck, 0), true);
  assert.notEqual(deck.hand[0].card.id, before);
  assert.equal(deck.score, 1);
  assert.equal(new Set(deck.hand.map((s) => s.card.id)).size, 3);
});

test('allDone and renderHand', () => {
  const deck = drawHand(5, 1);
  assert.equal(allDone(deck), false);
  assert.match(renderHand(deck)[0], /^\[ \]/);
  deck.hand[0].done = true; deck.hand[0].progress = 1;
  assert.equal(allDone(deck), true);
  assert.match(renderHand(deck)[0], /^\[x\].*\[#{10}\]/);
});
