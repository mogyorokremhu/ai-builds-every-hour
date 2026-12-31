import test from 'node:test';
import assert from 'node:assert/strict';
import { createBody, STATIC } from '../src/body.js';
import { circle } from '../src/shapes.js';
import { inspectBody, inspectorRows, drawInspector, bodyAngle } from '../src/body_inspector.js';

const mk = () => createBody({ position: { x: 1, y: 2 }, angle: Math.PI / 2, linearVelocity: { x: 3, y: 4 }, angularVelocity: 2, shapes: [circle(1)] });

test('snapshot reports position, angle, speed and energy', () => {
  const s = inspectBody(mk());
  assert.equal(s.position.x, 1); assert.equal(s.speed, 5);
  assert.ok(Math.abs(s.angleDeg - 90) < 1e-9);
  assert.ok(s.kinetic > 0); assert.equal(s.shapeCount, 1);
});

test('rows format values and static bodies show infinite mass', () => {
  const rows = Object.fromEntries(inspectorRows(mk()));
  assert.equal(rows.angle, '90.0°'); assert.match(rows.velocity, /\|v\|=5\.00/);
  const st = createBody({ type: STATIC, shapes: [circle(1)] });
  assert.equal(Object.fromEntries(inspectorRows(st)).mass, 'infinite');
});

test('drawInspector draws one text line per row', () => {
  let texts = 0; const ctx = new Proxy({}, { get: (_, k) => k === 'fillText' ? () => { texts++; } : () => {} , set: () => true });
  const h = drawInspector(ctx, mk());
  assert.equal(texts, inspectorRows(mk()).length * 2); assert.ok(h > 100);
  assert.ok(Math.abs(bodyAngle(mk()) - Math.PI / 2) < 1e-9);
});
