import test from 'node:test';
import assert from 'node:assert/strict';
import { hexToRgb, luminance, contrastRatio, meetsAA, auditPalette, accessibleName, findUnnamed, nextSystem, speakSystem, createAnnouncer } from '../src/ui/a11y.js';

test('hexToRgb handles short, long and bad input', () => {
  assert.deepEqual(hexToRgb('#fff'), [255, 255, 255]);
  assert.deepEqual(hexToRgb('#0b1020'), [11, 16, 32]);
  assert.equal(hexToRgb('red'), null);
});

test('contrast ratio matches WCAG reference values', () => {
  assert.equal(Math.round(contrastRatio('#000', '#fff')), 21);
  assert.equal(contrastRatio('#fff', '#fff'), 1);
  assert.ok(luminance('#fff') > luminance('#777'));
  assert.ok(Math.abs(contrastRatio('#777777', '#ffffff') - 4.48) < 0.02);
});

test('meetsAA thresholds', () => {
  assert.equal(meetsAA(4.49), false);
  assert.equal(meetsAA(4.5), true);
  assert.equal(meetsAA(3, true), true);
  assert.equal(meetsAA(2.9, true), false);
});

test('every stylesheet colour pair passes WCAG AA', () => {
  const bad = auditPalette().filter((r) => !r.pass);
  assert.deepEqual(bad, []);
});

test('accessible names and unnamed detection', () => {
  assert.equal(accessibleName({ ariaLabel: 'Close' }), 'Close');
  assert.equal(accessibleName({ text: ' Buy ' }), 'Buy');
  assert.equal(accessibleName({ tip: 'xp' }), 'xp');
  const bad = findUnnamed([{ text: 'OK' }, { text: '' }, { text: '×' }, { text: '×', ariaLabel: 'Close' }, { title: 'Help' }]);
  assert.equal(bad.length, 2);
});

const sys = [{ x: 0, y: 0 }, { x: 10, y: 1 }, { x: 5, y: 0 }, { x: -8, y: 0 }, { x: 0, y: 7 }, { x: 0, y: -3 }];
test('nextSystem picks nearest in direction', () => {
  assert.equal(nextSystem(sys, 0, 'ArrowRight'), 2);
  assert.equal(nextSystem(sys, 0, 'ArrowLeft'), 3);
  assert.equal(nextSystem(sys, 0, 'ArrowDown'), 4);
  assert.equal(nextSystem(sys, 0, 'ArrowUp'), 5);
  assert.equal(nextSystem(sys, 3, 'ArrowLeft'), null);
  assert.equal(nextSystem(sys, 0, 'a'), null);
});

test('speakSystem describes owner and station', () => {
  const g = { factions: [{ id: 'f1', name: 'Vega' }] };
  assert.match(speakSystem(g, { name: 'Sol', owner: 'f1', stations: [{}] }), /Sol, Vega, has a station/);
  assert.match(speakSystem(g, { name: 'X', owner: 'zz', stations: [] }), /unclaimed, no station/);
});

test('announcer re-announces repeated messages', () => {
  const r = { textContent: '' };
  const say = createAnnouncer(r);
  say('Hi'); assert.equal(r.textContent, 'Hi');
  say('Hi'); assert.notEqual(r.textContent, 'Hi');
  say(''); assert.ok(r.textContent.startsWith('Hi'));
});
