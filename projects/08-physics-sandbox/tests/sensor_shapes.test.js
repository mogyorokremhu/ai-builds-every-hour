import test from 'node:test';
import assert from 'node:assert/strict';
import { createSensors, addSensor, moveSensor, removeSensor, onSensor, shapesOverlap, sensorContents, stepSensors } from '../src/sensor_shapes.js';

const circ = (x, y, r) => ({ type: 'circle', x, y, r });
const box = (x0, y0, x1, y1) => ({ type: 'polygon', verts: [{ x: x0, y: y0 }, { x: x1, y: y0 }, { x: x1, y: y1 }, { x: x0, y: y1 }] });

test('shape overlap for all type combinations', () => {
  assert.ok(shapesOverlap(circ(0, 0, 1), circ(1.5, 0, 1)));
  assert.ok(!shapesOverlap(circ(0, 0, 1), circ(3, 0, 1)));
  assert.ok(shapesOverlap(circ(0, 0, 1), box(0.5, -1, 3, 1)));
  assert.ok(!shapesOverlap(circ(0, 0, 1), box(2, 2, 3, 3)));
  assert.ok(!shapesOverlap(circ(0, 0, 1), box(0.9, 0.9, 3, 3))); // corner miss
  assert.ok(shapesOverlap(box(0, 0, 2, 2), box(1, 1, 3, 3)));
  assert.ok(!shapesOverlap(box(0, 0, 1, 1), box(2, 0, 3, 1)));
});

test('enter, stay and exit events', () => {
  const w = createSensors();
  addSensor(w, 'zone', box(0, 0, 10, 10), { tag: 'goal' });
  const seen = [];
  onSensor(w, (e) => seen.push(e.type));
  assert.deepEqual(stepSensors(w, [{ id: 1, shape: circ(20, 5, 1) }]), []);
  const a = stepSensors(w, [{ id: 1, shape: circ(5, 5, 1) }]);
  assert.deepEqual(a, [{ type: 'enter', sensor: 'zone', target: 1, tag: 'goal' }]);
  assert.equal(stepSensors(w, [{ id: 1, shape: circ(6, 5, 1) }])[0].type, 'stay');
  assert.equal(stepSensors(w, [{ id: 1, shape: circ(30, 5, 1) }])[0].type, 'exit');
  assert.deepEqual(seen, ['enter', 'stay', 'exit']);
  assert.deepEqual(w.stats, { enter: 1, stay: 1, exit: 1 });
});

test('filter, move and remove', () => {
  const w = createSensors();
  addSensor(w, 1, circ(0, 0, 2), { filter: (id) => id !== 2 });
  const t = [{ id: 2, shape: circ(0, 0, 1) }, { id: 3, shape: circ(1, 0, 1) }];
  assert.deepEqual(sensorContents(w, 1, t), [3]);
  moveSensor(w, 1, circ(50, 0, 2));
  assert.deepEqual(sensorContents(w, 1, t), []);
  assert.throws(() => moveSensor(w, 9, circ(0, 0, 1)));
  assert.ok(removeSensor(w, 1));
  assert.deepEqual(stepSensors(w, t), []);
});

test('one target in two sensors fires both', () => {
  const w = createSensors();
  addSensor(w, 'a', circ(0, 0, 5));
  addSensor(w, 'b', box(-1, -1, 1, 1));
  const ev = stepSensors(w, [{ id: 7, shape: circ(0, 0, 0.5) }]);
  assert.equal(ev.length, 2);
  assert.deepEqual(ev.map((e) => e.sensor).sort(), ['a', 'b']);
});
