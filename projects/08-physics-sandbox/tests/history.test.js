import test from 'node:test';
import assert from 'node:assert/strict';
import { History, compose, propertyCommand, moveCommand } from '../src/history.js';
import { createWorld, addBody, getBody } from '../src/world.js';
import { createBody } from '../src/body.js';
import { box } from '../src/shapes.js';

const counter = (state, n = 1, extra = {}) => ({
  label: 'inc', redo() { state.v += n; }, undo() { state.v -= n; }, ...extra,
});

test('run / undo / redo and labels', () => {
  const h = new History(); const s = { v: 0 };
  h.run(counter(s, 5));
  assert.equal(s.v, 5); assert.equal(h.undoLabel, 'inc');
  assert.ok(h.undo()); assert.equal(s.v, 0); assert.ok(h.canRedo);
  assert.ok(h.redo()); assert.equal(s.v, 5);
  assert.equal(h.undo() && h.undo(), false);
});

test('new command clears redo stack; limit drops oldest', () => {
  const h = new History(3); const s = { v: 0 };
  h.run(counter(s)); h.run(counter(s)); h.undo();
  h.run(counter(s));
  assert.equal(h.canRedo, false);
  h.run(counter(s)); h.run(counter(s));
  assert.equal(h.undoStack.length, 3);
});

test('transaction groups into one step and undoes in reverse', () => {
  const h = new History(); const log = [];
  h.transaction('batch', () => {
    h.run({ label: 'a', redo() { log.push('a+'); }, undo() { log.push('a-'); } });
    h.run({ label: 'b', redo() { log.push('b+'); }, undo() { log.push('b-'); } });
  });
  assert.equal(h.undoStack.length, 1); assert.equal(h.undoLabel, 'batch');
  h.undo(); assert.deepEqual(log, ['a+', 'b+', 'b-', 'a-']);
});

test('change listeners fire and can unsubscribe', () => {
  const h = new History(); let n = 0;
  const off = h.onChange(() => n++);
  h.run(counter({ v: 0 })); h.undo(); assert.equal(n, 2);
  off(); h.redo(); assert.equal(n, 2);
});

test('property edits merge into one undo step and restore the original', () => {
  const w = createWorld();
  const a = addBody(w, createBody({ shapes: [box(1, 1)], density: 1 }));
  const h = new History();
  h.run(propertyCommand(w, [a.id], 'friction', 0.8));
  h.run(propertyCommand(w, [a.id], 'friction', 1.2));
  h.run(propertyCommand(w, [a.id], 'friction', 1.5));
  assert.equal(h.undoStack.length, 1);
  assert.equal(getBody(w, a.id).friction ?? a.friction, 1.5);
  h.undo(); assert.equal(a.friction, 0.5);
  h.redo(); assert.equal(a.friction, 1.5);
});

test('move command undoes exactly; compose works', () => {
  const w = createWorld();
  const a = addBody(w, createBody({ shapes: [box(1, 1)], position: { x: 1, y: 2 } }));
  const h = new History();
  h.run(compose('two', [moveCommand(w, [a.id], 3, 0, getBody), moveCommand(w, [a.id], 0, 4, getBody)]));
  assert.deepEqual(a.xf.p, { x: 4, y: 6 });
  h.undo();
  assert.deepEqual(a.xf.p, { x: 1, y: 2 });
});
