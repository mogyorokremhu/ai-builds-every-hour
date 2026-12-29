import test from 'node:test';
import assert from 'node:assert/strict';
import { createWorld, addBody } from '../src/world.js';
import { createBody, STATIC, DYNAMIC } from '../src/body.js';
import { box, circle } from '../src/shapes.js';
import { createRevoluteJoint } from '../src/revolute_joint.js';
import { createJointList } from '../src/joint.js';
import { validateScene } from '../src/scene_schema.js';
import { serializeWorld, serializeBody, serializeShape, sceneToJson } from '../src/scene_serialize.js';

function demo() {
  const w = createWorld({ gravity: { x: 0, y: -5 } });
  const g = addBody(w, createBody({ type: STATIC, position: { x: 0, y: 0 }, shapes: [box(5, 0.5)] }));
  const c = addBody(w, createBody({ type: DYNAMIC, position: { x: 1, y: 3 }, angle: 0.5, linearVelocity: { x: 2, y: 0 }, linearDamping: 0.1, shapes: [circle(0.5), box(0.2, 0.3, { x: 1, y: 0 }, 0.25)], density: 2 }));
  return { w, g, c };
}

test('serialized world validates against the schema', () => {
  const { w } = demo();
  const { scene, skippedJoints } = serializeWorld(w);
  assert.deepEqual(validateScene(scene), { ok: true, errors: [] });
  assert.equal(skippedJoints, 0);
  assert.deepEqual(scene.gravity, { x: 0, y: -5 });
  assert.equal(scene.bodies.length, 2);
});

test('defaults are omitted and non-defaults kept', () => {
  const { g, c } = demo();
  const sg = serializeBody(g);
  assert.equal('linearVelocity' in sg, false);
  assert.equal('linearDamping' in sg, false);
  const sc = serializeBody(c);
  assert.deepEqual(sc.linearVelocity, { x: 2, y: 0 });
  assert.equal(sc.linearDamping, 0.1);
  assert.equal(sc.angle, 0.5);
  assert.deepEqual(sc.shapes[1].center, { x: 1, y: 0 });
  assert.equal(sc.shapes[0].density, 2);
});

test('shape serialization handles polygons and rejects unknown types', () => {
  const poly = { type: 'polygon', verts: [{ x: 0, y: 0 }, { x: 1, y: 0 }, { x: 0, y: 1 }] };
  assert.equal(serializeShape(poly).verts.length, 3);
  assert.throws(() => serializeShape({ type: 'blob' }), TypeError);
});

test('joints with a def are written, others counted as skipped', () => {
  const { w, g, c } = demo();
  w.joints = createJointList();
  const j1 = createRevoluteJoint(g, c, { x: 0, y: 1 });
  j1.def = { anchor: { x: 0, y: 1 }, enableLimit: true, lowerAngle: -1, upperAngle: 1 };
  w.joints.add(j1);
  const { scene, skippedJoints } = serializeWorld(w);
  assert.equal(scene.joints.length, 1);
  assert.deepEqual(scene.joints[0], { type: 'revolute', bodyA: g.id, bodyB: c.id, anchor: { x: 0, y: 1 }, enableLimit: true, lowerAngle: -1, upperAngle: 1 });
  assert.equal(validateScene(scene).ok, true);
  delete j1.def;
  assert.equal(serializeWorld(w).skippedJoints, 1);
});

test('JSON output is deterministic and parses back', () => {
  const a = sceneToJson(demo().w), b = sceneToJson(demo().w);
  assert.equal(a, b);
  assert.equal(validateScene(JSON.parse(a)).ok, true);
  assert.ok(sceneToJson(demo().w, 2).includes('\n'));
});
