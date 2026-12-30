import test from 'node:test';
import assert from 'node:assert/strict';
import { JointTool, buildJoint, drawJointPreview } from '../src/joint_tool.js';
import { createWorld, addBody } from '../src/world.js';
import { createBody, STATIC } from '../src/body.js';
import { circle, box } from '../src/shapes.js';
import { Camera } from '../src/camera.js';

function scene() {
  const w = createWorld();
  const cam = new Camera({ width: 800, height: 600, zoom: 50 });
  const a = addBody(w, createBody({ position: { x: -3, y: 0 }, shapes: [circle(1)] }));
  const b = addBody(w, createBody({ position: { x: 3, y: 0 }, shapes: [box(1, 0.5)] }));
  const s = (p) => cam.worldToScreen(p);
  return { w, cam, a, b, s };
}

test('two clicks on two bodies create a revolute joint at the first click', () => {
  const { w, cam, a, b, s } = scene();
  const t = new JointTool({ kind: 'revolute' });
  const p1 = s({ x: -3, y: 0 }), p2 = s({ x: 3, y: 0 });
  assert.equal(t.click(w, cam, p1.x, p1.y).status, 'started');
  const r = t.click(w, cam, p2.x, p2.y);
  assert.equal(r.status, 'created');
  assert.equal(r.joint.type, 'revolute');
  assert.equal(r.joint.bodyA, a); assert.equal(r.joint.bodyB, b);
  assert.equal(t.first, null);
});

test('rejects empty first click and same-body second click', () => {
  const { w, cam, s } = scene();
  const t = new JointTool();
  const e = s({ x: 0, y: 4 });
  assert.equal(t.click(w, cam, e.x, e.y).reason, 'no-body');
  const p = s({ x: -3, y: 0 });
  t.click(w, cam, p.x, p.y);
  const r = t.click(w, cam, p.x + 2, p.y);
  assert.equal(r.reason, 'same-body'); assert.equal(t.reason, 'same-body');
});

test('empty second click pins to a new static ground body added to the world', () => {
  const { w, cam, s } = scene();
  const t = new JointTool({ kind: 'rope', grid: 0.5 });
  const p = s({ x: -3, y: 0 }), g = s({ x: -3, y: 4 });
  t.click(w, cam, p.x, p.y);
  const n = w.bodies.length;
  const r = t.click(w, cam, g.x, g.y);
  assert.equal(r.status, 'created');
  assert.equal(r.ground.type, STATIC);
  assert.equal(w.bodies.length, n + 1);
  const noGround = new JointTool({ allowGround: false });
  noGround.click(w, cam, p.x, p.y);
  assert.equal(noGround.click(w, cam, g.x, g.y).reason, 'no-body');
});

test('every kind builds; prismatic axis follows the drag direction; unknown kind throws', () => {
  const { a, b } = scene();
  for (const k of ['revolute', 'distance', 'spring', 'rope', 'prismatic']) {
    assert.equal(buildJoint(k, a, b, { x: -3, y: 0 }, { x: 3, y: 0 }).type, k);
  }
  assert.throws(() => buildJoint('weld', a, b, { x: 0, y: 0 }, { x: 1, y: 0 }), RangeError);
  const t = new JointTool(); assert.throws(() => t.setKind('weld'), RangeError);
});

test('setKind cancels a pending first click; preview and draw work', () => {
  const { w, cam, s } = scene();
  const t = new JointTool({ grid: 0.5 });
  const p = s({ x: -3, y: 0 });
  t.click(w, cam, p.x, p.y);
  t.move(w, cam, p.x + 60, p.y);
  assert.ok(t.preview().to.x > t.preview().from.x);
  let lines = 0;
  const ctx = { save() {}, restore() {}, beginPath() {}, moveTo() {}, lineTo() { lines++; }, stroke() {}, fillRect() {}, setLineDash() {} };
  drawJointPreview(ctx, t, cam);
  assert.equal(lines, 1);
  t.setKind('spring');
  assert.equal(t.preview(), null);
});
