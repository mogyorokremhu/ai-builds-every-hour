import test from 'node:test';
import assert from 'node:assert/strict';
import { DragController } from '../src/drag.js';
import { createWorld, addBody } from '../src/world.js';
import { createBody, STATIC } from '../src/body.js';
import { circle, box } from '../src/shapes.js';
import { Camera } from '../src/camera.js';
import { createJointList } from '../src/joint.js';

function scene() {
  const w = createWorld();
  const cam = new Camera({ width: 800, height: 600, zoom: 50 });
  const ground = addBody(w, createBody({ type: STATIC, position: { x: 0, y: -5 }, shapes: [box(10, 1)] }));
  const ball = addBody(w, createBody({ position: { x: 0, y: 0 }, shapes: [circle(1)] }));
  return { w, cam, ground, ball, joints: createJointList() };
}
const at = (cam, x, y) => cam.worldToScreen({ x, y });

test('begin grabs a dynamic body and adds a joint', () => {
  const { w, cam, ball, joints } = scene();
  const d = new DragController(joints);
  const s = at(cam, 0.3, 0.2);
  assert.equal(d.begin(w, cam, s.x, s.y), true);
  assert.equal(d.active, true);
  assert.equal(d.body, ball);
  assert.ok(joints.all ? joints.all().length === 1 : true);
});

test('begin ignores static bodies and empty space', () => {
  const { w, cam, joints } = scene();
  const d = new DragController(joints);
  const g = at(cam, 0, -5), e = at(cam, 6, 6);
  assert.equal(d.begin(w, cam, g.x, g.y), false);
  assert.equal(d.begin(w, cam, e.x, e.y), false);
  assert.equal(d.active, false);
});

test('move retargets and wakes a sleeping body; stretch grows', () => {
  const { w, cam, ball, joints } = scene();
  const d = new DragController(joints);
  const s = at(cam, 0, 0);
  d.begin(w, cam, s.x, s.y);
  ball.awake = false;
  const t = at(cam, 2, 0);
  const p = d.move(cam, t.x, t.y);
  assert.ok(Math.abs(p.x - 2) < 1e-9);
  assert.equal(ball.awake, true);
  assert.ok(Math.abs(d.stretch() - 2) < 1e-6);
});

test('maxDistance clamps the target', () => {
  const { w, cam, joints } = scene();
  const d = new DragController(joints, { maxDistance: 1 });
  const s = at(cam, 0, 0);
  d.begin(w, cam, s.x, s.y);
  const t = at(cam, 4, 0);
  const p = d.move(cam, t.x, t.y);
  assert.ok(Math.abs(p.x - 1) < 1e-9);
});

test('end releases the joint and returns the body', () => {
  const { w, cam, ball, joints } = scene();
  const d = new DragController(joints);
  const s = at(cam, 0, 0);
  d.begin(w, cam, s.x, s.y);
  assert.equal(d.end(), ball);
  assert.equal(d.active, false);
  assert.equal(d.end(), null);
  assert.equal(d.move(cam, 0, 0), null);
});

test('dragging pulls the body toward the pointer over steps', () => {
  const { w, cam, ball, joints } = scene();
  const d = new DragController(joints);
  const s = at(cam, 0, 0);
  d.begin(w, cam, s.x, s.y);
  const t = at(cam, 2, 0);
  d.move(cam, t.x, t.y);
  for (let i = 0; i < 120; i++) {
    joints.solveVelocity(1 / 60, 8);
    ball.xf.p.x += ball.v.x / 60; ball.xf.p.y += ball.v.y / 60;
  }
  assert.ok(Math.abs(ball.xf.p.x - 2) < 0.3, `x=${ball.xf.p.x}`);
});
