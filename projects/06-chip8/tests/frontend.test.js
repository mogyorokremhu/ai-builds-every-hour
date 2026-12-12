import { test } from 'node:test';
import assert from 'node:assert/strict';
import { Display } from '../src/display.js';
import { CanvasRenderer, litRuns, THEMES } from '../src/canvas-renderer.js';
import { DEFAULT_KEY_MAP, keyForChar, bindKeyboard, onScreenKeypad, KEYPAD_LAYOUT } from '../src/key-map.js';
import { Keypad } from '../src/keypad.js';

function fakeCtx() {
  return { fillStyle: '', calls: [], fillRect(...a) { this.calls.push([this.fillStyle, ...a]); } };
}

test('litRuns merges adjacent pixels into runs', () => {
  const d = new Display();
  d.drawSprite(0, 0, [0b11100000, 0b10100000]);
  assert.deepEqual(litRuns(d), [{ x: 0, y: 0, w: 3 }, { x: 0, y: 1, w: 1 }, { x: 2, y: 1, w: 1 }]);
});

test('render paints background then lit runs scaled, and clears dirty', () => {
  const ctx = fakeCtx();
  const r = new CanvasRenderer(ctx, { scale: 4, theme: 'mono' });
  const d = new Display();
  d.drawSprite(2, 1, [0b11000000]);
  assert.equal(r.render(d), true);
  assert.deepEqual(ctx.calls[0], [THEMES.mono.off, 0, 0, 256, 128]);
  assert.deepEqual(ctx.calls[1], [THEMES.mono.on, 8, 4, 8, 4]);
  assert.equal(d.dirty, false);
  assert.equal(r.render(d), false);
  assert.equal(r.render(d, true), true);
});

test('changing theme forces a repaint; unknown theme throws', () => {
  const r = new CanvasRenderer(fakeCtx());
  const d = new Display();
  r.render(d);
  assert.equal(r.render(d), false);
  r.setTheme('amber');
  assert.equal(r.render(d), true);
  assert.throws(() => r.setTheme('nope'), RangeError);
});

test('key map covers all 16 keys exactly once', () => {
  assert.equal(Object.keys(DEFAULT_KEY_MAP).length, 16);
  assert.deepEqual([...new Set(Object.values(DEFAULT_KEY_MAP))].sort((a, b) => a - b), [...Array(16).keys()]);
  assert.equal(keyForChar('Q'), 4);
  assert.equal(keyForChar('x'), 0);
  assert.equal(keyForChar('v'), 0xf);
  assert.equal(keyForChar('p'), -1);
});

test('bindKeyboard presses and releases, and detaches', () => {
  const handlers = {};
  const target = { addEventListener: (t, f) => { handlers[t] = f; }, removeEventListener: (t) => { delete handlers[t]; } };
  const pad = new Keypad();
  const off = bindKeyboard(target, pad);
  handlers.keydown({ key: 'w' });
  assert.equal(pad.isDown(5), true);
  handlers.keyup({ key: 'W' });
  assert.equal(pad.isDown(5), false);
  handlers.keydown({ key: 'Shift' });
  assert.equal(pad.mask(), 0);
  off();
  assert.equal(handlers.keydown, undefined);
});

test('on-screen keypad follows the classic layout', () => {
  const keys = onScreenKeypad();
  assert.equal(keys.length, 16);
  assert.deepEqual(keys.slice(0, 4).map((k) => k.label), ['1', '2', '3', 'C']);
  assert.equal(keys[13].label, '0');
  assert.equal(keys[13].qwerty, 'X');
  assert.equal(KEYPAD_LAYOUT[3][3], 0xf);
});
