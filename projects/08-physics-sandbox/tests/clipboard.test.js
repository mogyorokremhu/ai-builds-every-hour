import test from 'node:test';
import assert from 'node:assert/strict';
import { marqueeSelect, selectAll, invertSelection, copySelection, cutCommand, pasteCommand, duplicateCommand } from '../src/clipboard.js';
import { Selection } from '../src/selection.js';
import { History } from '../src/history.js';
import { createWorld, addBody } from '../src/world.js';
import { createBody } from '../src/body.js';
import { box, circle } from '../src/shapes.js';

function setup() {
  const w = createWorld();
  const a = addBody(w, createBody({ position: { x: 0, y: 0 }, shapes: [box(0.5, 0.5)] }));
  const b = addBody(w, createBody({ position: { x: 4, y: 0 }, shapes: [circle(0.5)] }));
  const c = addBody(w, createBody({ position: { x: 10, y: 5 }, shapes: [box(1, 1)] }));
  return { w, a, b, c, sel: new Selection() };
}

test('marquee selects intersecting bodies, additive keeps old', () => {
  const { w, a, b, c, sel } = setup();
  assert.equal(marqueeSelect(sel, w, { x0: -1, y0: -1, x1: 5, y1: 1 }), 2);
  assert.ok(sel.has(a.id) && sel.has(b.id) && !sel.has(c.id));
  marqueeSelect(sel, w, { x0: 9, y0: 4, x1: 11, y1: 6 }, { additive: true });
  assert.equal(sel.size, 3);
});

test('selectAll and invert', () => {
  const { w, a, sel } = setup();
  assert.equal(selectAll(sel, w), 3);
  sel.clear(); sel.add(a.id);
  assert.equal(invertSelection(sel, w), 2);
  assert.ok(!sel.has(a.id));
});

test('copy is relative to centre and drops ids', () => {
  const { w, a, b, sel } = setup();
  sel.add(a.id); sel.add(b.id);
  const clip = copySelection(sel, w);
  assert.equal(clip.items.length, 2);
  assert.equal(clip.items[0].position.x, -2);
  assert.equal(clip.items[0].id, undefined);
  assert.equal(copySelection(new Selection(), w), null);
});

test('paste adds new bodies, selects them, undo removes', () => {
  const { w, a, b, sel } = setup();
  sel.add(a.id); sel.add(b.id);
  const clip = copySelection(sel, w);
  const h = new History();
  h.run(pasteCommand(clip, w, sel, { x: 20, y: 0 }));
  assert.equal(w.bodies.length, 5);
  assert.equal(sel.size, 2);
  assert.ok(!sel.has(a.id));
  const pasted = sel.list().map((id) => w.byId.get(id));
  assert.ok(Math.abs(pasted[0].xf.p.x - 18) < 1e-9);
  h.undo();
  assert.equal(w.bodies.length, 3);
  h.redo();
  assert.equal(w.bodies.length, 5);
});

test('cut removes bodies and undo restores them', () => {
  const { w, a, sel } = setup();
  sel.add(a.id);
  const { clip, cmd } = cutCommand(sel, w);
  const h = new History();
  h.run(cmd);
  assert.equal(w.bodies.length, 2);
  assert.equal(clip.items.length, 1);
  h.undo();
  assert.equal(w.bodies.length, 3);
  assert.ok(sel.has(a.id));
});

test('duplicate offsets copies', () => {
  const { w, c, sel } = setup();
  sel.add(c.id);
  const cmd = duplicateCommand(sel, w, { x: 1, y: 1 });
  cmd.redo();
  assert.equal(cmd.label, 'Duplicate');
  const d = w.byId.get(sel.list()[0]);
  assert.ok(Math.abs(d.xf.p.x - 11) < 1e-9 && Math.abs(d.xf.p.y - 6) < 1e-9);
});
