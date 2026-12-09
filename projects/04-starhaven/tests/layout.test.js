import test from 'node:test';
import assert from 'node:assert/strict';
import { PANELS, DOCKS, breakpoint, defaultLayout, normalizeLayout, movePanel, nextDock, toggleCollapsed, setActiveTab, layoutView, panelsIn, loadLayout, saveLayout, LAYOUT_KEY } from '../src/ui/layout.js';

test('breakpoints', () => {
  assert.equal(breakpoint(390), 'phone');
  assert.equal(breakpoint(699), 'phone');
  assert.equal(breakpoint(700), 'tablet');
  assert.equal(breakpoint(1099), 'tablet');
  assert.equal(breakpoint(1400), 'desktop');
});

test('default layouts place every panel in a valid dock', () => {
  for (const bp of ['phone', 'tablet', 'desktop']) {
    const l = defaultLayout(bp);
    for (const p of PANELS) assert.ok(DOCKS.includes(l.dock[p.id]), `${bp}/${p.id}`);
  }
  assert.equal(panelsIn(defaultLayout('phone'), 'bottom').length, PANELS.length);
});

test('normalizeLayout repairs junk', () => {
  assert.deepEqual(normalizeLayout(null, 'desktop'), defaultLayout('desktop'));
  const l = normalizeLayout({ dock: { trade: 'moon', ship: 'left' }, collapsed: { ship: true, nope: true }, active: { bottom: 'zzz' } }, 'desktop');
  assert.equal(l.dock.trade, defaultLayout('desktop').dock.trade);
  assert.equal(l.dock.ship, 'left');
  assert.deepEqual(l.collapsed, { ship: true });
  assert.ok(panelsIn(l, 'bottom').includes(l.active.bottom));
});

test('moving panels keeps the bottom tab valid', () => {
  let l = defaultLayout('desktop');
  l = movePanel(l, 'trade', 'bottom');
  assert.equal(l.active.bottom, 'trade');
  l = movePanel(l, 'trade', 'hidden');
  assert.ok(panelsIn(l, 'bottom').includes(l.active.bottom));
  assert.equal(movePanel(l, 'trade', 'nowhere'), l);
  assert.equal(movePanel(l, 'ghost', 'left'), l);
});

test('nextDock cycles through all docks', () => {
  let d = 'left'; const seen = [];
  for (let i = 0; i < DOCKS.length; i++) { seen.push(d); d = nextDock(d); }
  assert.deepEqual(seen, DOCKS);
  assert.equal(d, 'left');
});

test('collapse toggles and tabs only show one bottom panel', () => {
  let l = toggleCollapsed(defaultLayout('desktop'), 'ship');
  assert.equal(layoutView(l, 'desktop').find((v) => v.id === 'ship').collapsed, true);
  l = toggleCollapsed(l, 'ship');
  assert.equal(layoutView(l, 'desktop').find((v) => v.id === 'ship').collapsed, false);
  const p = defaultLayout('phone');
  assert.equal(layoutView(p, 'phone').filter((v) => v.visible).length, 1);
  const p2 = setActiveTab(p, 'journal');
  assert.equal(layoutView(p2, 'phone').find((v) => v.visible).id, 'journal');
  assert.equal(setActiveTab(defaultLayout('desktop'), 'ship').active.bottom, defaultLayout('desktop').active.bottom);
});

test('layout persists through storage and survives bad JSON', () => {
  const mem = new Map(); const st = { getItem: (k) => mem.get(k) ?? null, setItem: (k, v) => mem.set(k, v) };
  const l = movePanel(defaultLayout('desktop'), 'achievements', 'left');
  saveLayout(st, l);
  assert.equal(loadLayout(st, 'desktop').dock.achievements, 'left');
  mem.set(LAYOUT_KEY, '{oops');
  assert.deepEqual(loadLayout(st, 'desktop'), defaultLayout('desktop'));
  assert.doesNotThrow(() => saveLayout({ setItem() { throw new Error('full'); } }, l));
});
