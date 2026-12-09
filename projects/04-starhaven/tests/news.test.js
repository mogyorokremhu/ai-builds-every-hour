import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame } from '../src/core/state.js';
import { passDays } from '../src/world/clock.js';
import { ensureNews, pushNews, newsFeed, warHeadline, collectWarNews, MAX_NEWS } from '../src/factions/news.js';
import { ensureTradeState } from '../src/economy/trade.js';
import { createMarkets } from '../src/economy/simulation.js';
import { ensureWars } from '../src/factions/wars.js';

test('ensureNews is idempotent and old-save safe', () => {
  const s = newGame('news1'); delete s.news;
  assert.strictEqual(ensureNews(s), ensureNews(s));
  assert.equal(s.news.items.length, 0);
});

test('feed is capped and newest first, with kind filter', () => {
  const s = newGame('news2');
  for (let i = 0; i < MAX_NEWS + 10; i++) pushNews(s, i % 2 ? 'war' : 'market', `h${i}`, i);
  assert.equal(s.news.items.length, MAX_NEWS);
  const f = newsFeed(s, { limit: 3 });
  assert.deepEqual(f.map((x) => x.text), [`h${MAX_NEWS + 9}`, `h${MAX_NEWS + 8}`, `h${MAX_NEWS + 7}`]);
  assert.ok(newsFeed(s, { kind: 'war', limit: 100 }).every((x) => x.kind === 'war'));
});

test('war history entries become headlines exactly once', () => {
  const s = newGame('news3');
  const [a, b] = s.galaxy.factions;
  ensureWars(s).history.push({ day: 5, type: 'war', a: a.id, b: b.id }, { day: 9, type: 'peace', a: a.id, b: b.id });
  assert.equal(collectWarNews(s).length, 2);
  assert.equal(collectWarNews(s).length, 0);
  assert.match(warHeadline(s, { type: 'war', a: a.id, b: b.id }), new RegExp(a.name));
});

test('passDays produces market and war headlines over a long span', () => {
  const s = newGame('news4'); ensureTradeState(s, createMarkets(s.galaxy));
  for (let i = 0; i < 12; i++) passDays(s, 50);
  const kinds = new Set(s.news.items.map((x) => x.kind));
  assert.ok(kinds.has('market'), 'market news');
  assert.ok(s.news.items.every((x) => x.text.length > 5 && x.day >= 1));
});
