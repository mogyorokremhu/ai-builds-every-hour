import test from 'node:test';
import assert from 'node:assert/strict';
import { ThrowTool } from '../src/throw.js';
import { createWorld, addBody } from '../src/world.js';
import { createBody, STATIC } from '../src/body.js';
import { circle, box } from '../src/shapes.js';
import { Camera } from '../src/camera.js';

function scene() {
  const w = createWorld();
  const cam = new Camera({ width: 800, height: 600, zoom: 50 });
  addBody(w, createBody({ type: STATIC, position: { x: 0, y: -5 }, shapes: [box(10, 1)] }));
  const ball = addBody(w, createBody({ position: { x: 0, y: 0 }, shapes: [circle(1)] }));
  return { w, cam, ball };
}
const at = (cam, x, y) => cam.worldToScreen({ x, y });

test('begin picks dynamic bodies only', () => {
  const { w, cam, ball } = scene();
  const t = new ThrowTool();
  const g = at(cam, 0, -5);
  assert.equal(t.begin(w, cam, g.x, g.y), false);
  const s = at(cam, 0, 0);
  assert.equal(t.begin(w, cam, s.x, s.y), true);
  assert.equal(t.body, ball);
});

test('release velocity is proportional to drag and clamped', () => {
  const { w, cam, ball } = scene();
  const t = new ThrowTool({ strength: 4, maxSpeed: 10 });
  const s = at(cam, 0, 0); t.begin(w, cam, s.x, s.y);
  const e = at(cam, 1, 0);
  const v = t.move(cam, e.x, e.y);
  assert.ok(Math.abs(v.x - 4) < 1e-9 && Math.abs(v.y) < 1e-9);
  const far = at(cam, 10, 0); t.move(cam, far.x, far.y);
  const r = t.release();
  assert.ok(Math.abs(Math.hypot(r.velocity.x, r.velocity.y) - 10) < 1e-9);
  assert.equal(ball.v.x, r.velocity.x);
  assert.equal(t.active, false);
});

test('slingshot mode throws opposite to the drag', () => {
  const { w, cam } = scene();
  const t = new ThrowTool({ strength: 2, slingshot: true });
  const s = at(cam, 0, 0); t.begin(w, cam, s.x, s.y);
  const e = at(cam, -1, 0); t.move(cam, e.x, e.y);
  assert.ok(t.velocity().x > 0);
});

test('preview follows a parabola and cancel leaves the body alone', () => {
  const { w, cam, ball } = scene();
  const t = new ThrowTool({ strength: 2 });
  const s = at(cam, 0, 0); t.begin(w, cam, s.x, s.y);
  const e = at(cam, 2, 0); t.move(cam, e.x, e.y);
  const p = t.preview({ x: 0, y: -10 }, 4, 0.5);
  assert.equal(p.length, 4);
  assert.ok(Math.abs(p[1].y - (0.5 * -10 * 1)) < 1e-6 + 0.0 + Math.abs(t.start.y));
  assert.ok(p[3].y < p[0].y);
  t.cancel();
  assert.equal(t.release(), null);
  assert.equal(ball.v.x, 0);
});
