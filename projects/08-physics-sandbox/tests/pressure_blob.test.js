import test from 'node:test';
import assert from 'node:assert/strict';
import { createPressureBody, stepPressureBody, bodyPressure, pump, polygonArea, pressureCenter } from '../src/pressure_blob.js';

test('initial pressure matches the requested value', () => {
  const b = createPressureBody({ pressure: 2 });
  assert.ok(Math.abs(bodyPressure(b) - 2) < 1e-9);
});
test('pumping gas raises pressure and inflates the body', () => {
  const b = createPressureBody({ radius: 1, count: 24, pressure: 40 });
  const a0 = polygonArea(b.pts);
  pump(b, b.gas * 0.5);
  for (let i = 0; i < 4000; i++) stepPressureBody(b, 0.001, { x: 0, y: 0 });
  assert.ok(polygonArea(b.pts) > a0 * 1.05);
});
test('venting gas lowers pressure and clamps at zero', () => {
  const b = createPressureBody({ pressure: 40, count: 24 });
  pump(b, -b.gas * 0.5);
  for (let i = 0; i < 4000; i++) stepPressureBody(b, 0.001, { x: 0, y: 0 });
  assert.ok(bodyPressure(b) < 25);
  pump(b, -1e9);
  assert.equal(b.gas, 0);
});
test('stays inflated and rests on the floor under gravity', () => {
  const b = createPressureBody({ y: 3, radius: 0.5, count: 20, pressure: 80 });
  for (let i = 0; i < 8000; i++) stepPressureBody(b, 0.0005, { x: 0, y: -9.81 }, 0);
  assert.ok(b.pts.every((p) => p.y >= -1e-9));
  assert.ok(polygonArea(b.pts) > 0.3);
  assert.ok(pressureCenter(b).y < 1);
});
test('rejects bad options', () => {
  assert.throws(() => createPressureBody({ count: 2 }), RangeError);
  assert.throws(() => createPressureBody({ radius: 0 }), RangeError);
});
