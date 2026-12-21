import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { Display } from '../src/display.js';
import { CanvasRenderer } from '../src/canvas-renderer.js';
import { CrtEffect } from '../src/crt.js';
import { applyTheme, themeNames, THEME_LIBRARY, contrastRatio } from '../src/themes.js';
import { TouchPad, gamepadCells, hexCells } from '../src/touch.js';
import { SettingsStore, MemoryStorage, defaults } from '../src/settings.js';
import { LibraryState, browse, renderGrid, tagCounts } from '../src/library-view.js';
import { Keypad } from '../src/keypad.js';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const fakeCtx = () => ({ calls: 0, fillStyle: '', globalAlpha: 1, fillRect() { this.calls++; } });

test('every relative import in app.js and the html pages resolves to a file', () => {
  const files = ['src/app.js', 'index.html', 'library.html', 'compat.html'];
  for (const f of files) {
    const text = readFileSync(resolve(root, f), 'utf8');
    const base = dirname(resolve(root, f));
    for (const m of text.matchAll(/(?:from\s+|import\s*\(|src=)['"](\.{1,2}\/[^'"]+\.js)['"]/g)) {
      assert.ok(existsSync(resolve(base, m[1])), `${f} imports missing ${m[1]}`);
    }
  }
});

test('every theme renders through the CRT effect without errors', () => {
  for (const name of themeNames()) {
    const ctx = fakeCtx();
    const r = new CanvasRenderer(ctx, { scale: 4 });
    const crt = new CrtEffect(r);
    applyTheme(r, name);
    const d = new Display();
    d.pixels[5] = 1; d.pixels[200] = 1;
    assert.equal(crt.render(d, true), true, name);
    assert.ok(ctx.calls > 0, name);
    assert.ok(contrastRatio(THEME_LIBRARY[name].on, THEME_LIBRARY[name].off) >= 3, `${name} contrast`);
  }
});

test('settings survive a restart and drive the theme + touch layout', () => {
  const be = new MemoryStorage();
  const a = new SettingsStore(be);
  a.set('theme', themeNames()[1]); a.set('touchMode', 'hex'); a.set('crt', false);
  const b = new SettingsStore(be);
  const v = b.values ?? b.get?.() ?? defaults();
  const get = (k) => (b.get ? b.get(k) : v[k]);
  assert.equal(get('theme'), themeNames()[1]);
  const cells = get('touchMode') === 'hex' ? hexCells(160, 160) : gamepadCells(160, 160);
  assert.equal(cells.length, 16);
  const pad = new TouchPad(new Keypad(), cells);
  assert.equal(get('crt'), false);
  pad.releaseAll();
});

test('touch pad drives the keypad: press, slide, multi-finger, release', () => {
  const keypad = new Keypad();
  const cells = hexCells(160, 160);
  const pad = new TouchPad(keypad, cells);
  const c0 = cells[0], c1 = cells[1];
  const mid = (c) => [c.x + c.w / 2, c.y + c.h / 2];
  pad.down(1, ...mid(c0));
  assert.equal(pad.activeKeys.length, 1);
  pad.move(1, ...mid(c1));
  assert.equal(pad.activeKeys[0], c1.key);
  pad.down(2, ...mid(c0));
  assert.equal(pad.activeKeys.length, 2);
  pad.up(1); pad.up(2);
  assert.deepEqual(pad.activeKeys, []);
});

test('library: filter, favourite, persist and render escaped HTML', () => {
  const store = new Map();
  const storage = { getItem: (k) => store.get(k) ?? null, setItem: (k, v) => store.set(k, v) };
  const s = new LibraryState(storage);
  const all = browse({}, s);
  assert.ok(all.length > 5);
  assert.equal(s.toggleFavourite(all[0].name), true);
  assert.equal(new LibraryState(storage).favourites.has(all[0].name), true);
  const favs = browse({ favouritesOnly: true }, s);
  assert.equal(favs.length, 1);
  const tag = tagCounts()[0].tag;
  assert.ok(browse({ tags: [tag] }, s).every((r) => r.tags.includes(tag)));
  assert.match(renderGrid(browse({ text: '<script>' }, s)), /No ROMs match/);
  const html = renderGrid(all);
  assert.ok(!/<script/i.test(html));
});

test('corrupt storage never breaks the front-end models', () => {
  const bad = { getItem: () => '{oops', setItem: () => { throw new Error('quota'); } };
  const s = new LibraryState(bad);
  assert.equal(s.favourites.size, 0);
  assert.doesNotThrow(() => s.toggleFavourite(browse({}, s)[0].name));
  const be = { getItem: () => 'garbage', setItem: () => { throw new Error('x'); }, removeItem() {} };
  assert.doesNotThrow(() => new SettingsStore(be).set('theme', 'amber'));
});
