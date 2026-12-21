import test from 'node:test';
import assert from 'node:assert/strict';
import { Display } from '../src/display.js';
import { CanvasRenderer, THEMES } from '../src/canvas-renderer.js';
import {
  THEME_LIBRARY, hexToRgb, rgbToHex, luminance, contrastRatio, mix, paletteFor,
  themeNames, registerLibrary, addCustomTheme, applyTheme, rankByContrast,
} from '../src/themes.js';

const fakeCtx = () => ({ calls: [], fillStyle: '', fillRect(...a) { this.calls.push([this.fillStyle, ...a]); } });

test('hex conversions round-trip and reject junk', () => {
  assert.deepEqual(hexToRgb('#ff8000'), [255, 128, 0]);
  assert.equal(rgbToHex([255, 128, 0]), '#ff8000');
  assert.equal(rgbToHex([300, -5, 0.4]), '#ff0000');
  assert.throws(() => hexToRgb('red'), RangeError);
});

test('contrast ratio matches WCAG extremes', () => {
  assert.equal(contrastRatio('#000000', '#ffffff').toFixed(1), '21.0');
  assert.equal(contrastRatio('#336699', '#336699'), 1);
  assert.ok(luminance('#ffffff') > luminance('#777777'));
});

test('mix blends endpoints', () => {
  assert.equal(mix('#000000', '#ffffff', 0), '#000000');
  assert.equal(mix('#000000', '#ffffff', 1), '#ffffff');
  assert.equal(mix('#000000', '#ffffff', 0.5), '#808080');
});

test('every library theme is readable and has a valid palette', () => {
  for (const n of themeNames()) {
    const t = THEME_LIBRARY[n];
    assert.ok(contrastRatio(t.on, t.off) >= 4.5, `${n} contrast`);
    const p = paletteFor(t);
    assert.equal(p.length, 4);
    assert.equal(p[0], t.palette ? t.palette[0] : t.off);
  }
});

test('registerLibrary exposes all themes to the renderer', () => {
  registerLibrary();
  for (const n of themeNames()) assert.deepEqual(THEMES[n], { on: THEME_LIBRARY[n].on, off: THEME_LIBRARY[n].off });
});

test('custom themes are validated', () => {
  assert.throws(() => addCustomTheme('Bad Name', '#ffffff', '#000000'), RangeError);
  assert.throws(() => addCustomTheme('green', '#ffffff', '#000000'), RangeError);
  assert.throws(() => addCustomTheme('murky', '#222222', '#202020'), /contrast/);
  const t = addCustomTheme('neon-test', '#00ffaa', '#100020');
  assert.equal(t.custom, true);
  assert.deepEqual(THEMES['neon-test'], { on: '#00ffaa', off: '#100020' });
});

test('applyTheme paints with the chosen colours in both modes', () => {
  const d = new Display();
  d.pixels[0] = 1; d.planes[0][0] = 1; d.dirty = true;
  const ctx = fakeCtx();
  const r = new CanvasRenderer(ctx);
  applyTheme(r, 'amber');
  r.render(d);
  assert.equal(ctx.calls[0][0], THEMES.amber.off);
  assert.equal(ctx.calls[1][0], THEMES.amber.on);
  const ctx2 = fakeCtx();
  const r2 = new CanvasRenderer(ctx2);
  applyTheme(r2, 'cga', 'palette');
  r2.render(d, true);
  assert.equal(ctx2.calls[1][0], '#55ffff');
  assert.throws(() => applyTheme(r2, 'nope'), RangeError);
});

test('rankByContrast is sorted descending', () => {
  const r = rankByContrast();
  assert.equal(r.length, themeNames().length);
  for (let i = 1; i < r.length; i++) assert.ok(r[i - 1].ratio >= r[i].ratio);
});
