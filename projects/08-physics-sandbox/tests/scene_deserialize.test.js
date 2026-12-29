import test from 'node:test';
import assert from 'node:assert/strict';
import { createWorld, addBody, getBody } from '../src/world.js';
import { createBody, STATIC, DYNAMIC } from '../src/body.js';
import { box, circle } from '../src/shapes.js';
import { createRevoluteJoint } from '../src/revolute_joint.js';
import { createJointList } from '../src/joint.js';
import { serializeWorld, sceneToJson } from '../src/scene_serialize.js';
import { deserializeScene, worldFromJson } from '../src/scene_deserialize.js';

function demo() {
  const w = createWorld({ gravity: { x: 0, y: -5 } });
  w.joints = createJointList();
  const g = addBody(w, createBody({ type: STATIC, position: { x: 0, y: 0 }, shapes: [box(5, 0.5)] }));
  const c = addBody(w, createBody({ type: DYNAMIC, position: { x: 1, y: 3 }, angle: 0.5, linearVelocity: { x: 2, y: 0 }, linearDamping: 0.1, shapes: [circle(0.5)], density: 2 }));
  const j = createRevoluteJoint(g, c, { x: 0, y: 1 }, { enableLimit: true, lowerAngle: -1, upperAngle: 1 });
  j.def = { anchor: { x: 0, y: 1 }, enableLimit: true, lowerAngle: -1, upperAngle: 1 };
  w.joints.add(j);
  return w;
}

test('round trip reproduces identical JSON', () => {
  const json = sceneToJson(demo());
  const { world } = worldFromJson(json);
  assert.equal(sceneToJson(world), json);
});

test('bodies keep ids, mass and gravity', () => {
  const src = demo();
  const { world, bodiesById } = deserializeScene(serializeWorld(src).scene);
  assert.deepEqual(world.gravity, { x: 0, y: -5 });
  assert.equal(getBody(world, 2), bodiesById.get(2));
  assert.ok(Math.abs(world.byId.get(2).mass - src.byId.get(2).mass) < 1e-9);
  assert.equal(world.byId.get(1).invMass, 0);
});

test('ids with gaps are preserved and nextId moves past them', () => {
  const scene = { version: 1, bodies: [
    { id: 7, type: 'static', position: { x: 0, y: 0 }, shapes: [{ type: 'box', hx: 1, hy: 1 }] },
    { id: 3, type: 'dynamic', position: { x: 0, y: 2 }, shapes: [{ type: 'circle', r: 0.5 }] },
  ] };
  const { world } = deserializeScene(scene);
  assert.deepEqual(world.bodies.map((b) => b.id), [7, 3]);
  assert.equal(world.nextId, 8);
  const extra = addBody(world, createBody({ shapes: [circle(1)] }));
  assert.equal(extra.id, 8);
});

test('joint is rebuilt with options and def', () => {
  const { world } = deserializeScene(serializeWorld(demo()).scene);
  const [j] = world.joints.joints;
  assert.equal(j.type, 'revolute');
  assert.deepEqual(j.def.anchor, { x: 0, y: 1 });
  assert.equal(world.joints.joints.length, 1);
});

test('invalid input is reported clearly', () => {
  assert.throws(() => worldFromJson('{nope'), /not valid JSON/);
  assert.throws(() => deserializeScene({ version: 1, bodies: [{ id: 1, type: 'x' }] }), /invalid scene/);
});

test('rebuilt world simulates: a ball falls under gravity', async () => {
  const { stepWorld } = await import('../src/world.js');
  const { world } = worldFromJson(sceneToJson(demo()));
  const y0 = world.byId.get(2).xf.p.y;
  for (let i = 0; i < 10; i++) stepWorld(world, 1 / 60);
  assert.ok(world.byId.get(2).xf.p.y < y0);
});
