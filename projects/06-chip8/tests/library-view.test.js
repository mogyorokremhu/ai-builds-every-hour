import test from 'node:test';
import assert from 'node:assert/strict';
import { esc, tagCounts, LibraryState, browse, renderCard, renderGrid } from '../src/library-view.js';
import { MemoryStorage } from '../src/settings.js';

test('esc escapes markup characters', () => {
  assert.equal(esc('<a href="x">&\'</a>'), '&lt;a href=&quot;x&quot;&gt;&amp;&#39;&lt;/a&gt;');
});

test('tagCounts is sorted by count then name', () => {
  const t = tagCounts();
  assert.ok(t.length > 3);
  for (let i = 1; i < t.length; i++) assert.ok(t[i - 1].count > t[i].count || (t[i - 1].count === t[i].count && t[i - 1].tag <= t[i].tag));
});

test('browse filters by text and tags', () => {
  assert.deepEqual(browse({ text: 'tetris' }).map((r) => r.name), ['blocks']);
  const games = browse({ tags: ['game'] });
  assert.ok(games.length >= 4 && games.every((r) => r.tags.includes('game')));
  assert.deepEqual(browse({ tags: ['game', 'puzzle'] }).map((r) => r.name), ['lights out']);
  assert.equal(browse({ text: 'zzzz-nothing' }).length, 0);
});

test('sorting by title, size and favourites', () => {
  const s = new LibraryState();
  const titles = browse({ sort: 'title' }, s).map((r) => r.title);
  assert.deepEqual(titles, [...titles].sort((a, b) => a.localeCompare(b)));
  s.toggleFavourite('snake');
  assert.equal(browse({ sort: 'favourites' }, s)[0].name, 'snake');
  const sizes = browse({ sort: 'size' }, s, (n) => n.length).map((r) => r.name.length);
  assert.deepEqual(sizes, [...sizes].sort((a, b) => a - b));
  assert.deepEqual(browse({ favouritesOnly: true }, s).map((r) => r.name), ['snake']);
});

test('favourites toggle and ignore unknown ROMs', () => {
  const s = new LibraryState();
  assert.equal(s.toggleFavourite('Pong'), true);
  assert.equal(s.toggleFavourite('pong'), false);
  assert.equal(s.toggleFavourite('nope'), false);
  assert.equal(s.favourites.size, 0);
});

test('recent list is deduplicated, capped and persisted', () => {
  const st = new MemoryStorage();
  const s = new LibraryState(st);
  for (const n of ['pong', 'snake', 'maze', 'life', 'tune', 'bounce', 'pong']) s.played(n);
  assert.deepEqual(s.recent, ['pong', 'bounce', 'tune', 'life', 'maze']);
  s.toggleFavourite('maze');
  const again = new LibraryState(st);
  assert.deepEqual(again.recent, s.recent);
  assert.ok(again.favourites.has('maze'));
});

test('corrupt storage starts empty', () => {
  const st = new MemoryStorage();
  st.setItem('chip8.library', '{not json');
  const s = new LibraryState(st);
  assert.equal(s.favourites.size, 0);
  assert.equal(s.recent.length, 0);
});

test('cards are escaped and show favourite state', () => {
  const html = renderCard({ name: 'x"y', title: '<b>T</b>', description: 'd', keys: 'k', author: 'a', year: 1, size: 10, tags: ['<t>'], favourite: true });
  assert.ok(!html.includes('<b>T'));
  assert.ok(html.includes('&lt;b&gt;T') && html.includes('★') && html.includes('Unfavourite'));
  assert.ok(renderGrid([]).includes('No ROMs match'));
});
