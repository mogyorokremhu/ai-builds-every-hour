import test from 'node:test';
import assert from 'node:assert/strict';
import { createBody, STATIC, KINEMATIC } from '../src/body.js';
import { circle, box } from '../src/shapes.js';
import { step } from '../src/integrator.js';
import { packBodies, unpackInto, readBody, integrateStore, compareIntegration } from '../src/body_store.js';

const make = () => [
  createBody({ position: { x: 1, y: 5 }, angle: 0.3, angularVelocity: 1.5, linearVelocity: { x: 2, y: 0 }, linearDamping: 0.1, angularDamping: 0.2, shapes: [box(0.5)] }),
  createBody({ position: { x: -3, y: 2 }, shapes: [circle(0.4), box(0.2)], gravityScale: 0.5 }),
  createBody({ type: STATIC, position: { x: 0, y: 0 }, shapes: [box(5)] }),
  createBody({ type: KINEMATIC, position: { x: 4, y: 4 }, linearVelocity: { x: 1, y: -1 }, angularVelocity: 2 }),
];

test('store matches the object integrator over many steps', () => {
  const objs = make(), s = packBodies(make());
  for (let i = 0; i < 100; i++) { objs.forEach((b) => step(b, 1 / 60, { x: 0, y: -9.81 })); integrateStore(s, 1 / 60, 0, -9.81); }
  objs.forEach((b, i) => {
    const r = readBody(s, i);
    assert.ok(Math.abs(r.p.x - b.xf.p.x) < 1e-9 && Math.abs(r.p.y - b.xf.p.y) < 1e-9);
    assert.ok(Math.abs(r.q.s - b.xf.q.s) < 1e-9 && Math.abs(r.w - b.w) < 1e-9);
  });
});

test('static bodies never move and forces are cleared', () => {
  const bodies = make();
  bodies[1].force.x = 10;
  const s = packBodies(bodies);
  integrateStore(s, 0.1, 0, -9.81);
  assert.equal(readBody(s, 2).p.y, 0);
  assert.equal(s.fx[1], 0);
});

test('unpackInto round-trips state', () => {
  const bodies = make(), s = packBodies(bodies);
  integrateStore(s, 1 / 60, 0, -9.81);
  unpackInto(s, bodies);
  assert.equal(bodies[0].xf.p.y, s.py[0]);
  assert.equal(bodies[3].v.x, 1);
});

test('compareIntegration uses the injected clock', () => {
  let t = 0;
  const r = compareIntegration(make, step, { steps: 3, now: () => (t += 10) });
  assert.equal(r.objectMs, 10); assert.equal(r.storeMs, 10); assert.equal(r.speedup, 1);
});
