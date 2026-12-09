import test from 'node:test';
import assert from 'node:assert/strict';
import { TOOLTIPS, HELP_SECTIONS, searchHelp, tooltipFor, placeTooltip } from '../src/ui/help.js';

test('every tooltip and help section has text; ids unique', () => {
  for (const v of Object.values(TOOLTIPS)) assert.ok(v.length > 10);
  const ids = HELP_SECTIONS.map((s) => s.id);
  assert.equal(new Set(ids).size, ids.length);
});
test('empty query returns all sections', () => {
  assert.equal(searchHelp('').length, HELP_SECTIONS.length);
  assert.equal(searchHelp(null).length, HELP_SECTIONS.length);
});
test('search ranks title matches first and requires all terms', () => {
  const r = searchHelp('combat');
  assert.equal(r[0].id, 'combat');
  assert.equal(searchHelp('zzzz').length, 0);
  assert.equal(searchHelp('fuel jump')[0].id, 'travel');
  assert.equal(searchHelp('TRADING')[0].id, 'trade');
});
test('tooltipFor unknown key is null', () => {
  assert.equal(tooltipFor('nope'), null);
  assert.match(tooltipFor('fuel'), /Fuel/);
});
test('placeTooltip flips above near the bottom and clamps to the viewport', () => {
  const vp = { w: 800, h: 600 };
  const below = placeTooltip({ x: 100, y: 100, w: 40, h: 20 }, { w: 100, h: 30 }, vp);
  assert.equal(below.y, 126);
  const above = placeTooltip({ x: 100, y: 580, w: 40, h: 20 }, { w: 100, h: 30 }, vp);
  assert.ok(above.y < 580);
  const edge = placeTooltip({ x: 790, y: 10, w: 10, h: 10 }, { w: 200, h: 30 }, vp);
  assert.equal(edge.x, 596);
});
