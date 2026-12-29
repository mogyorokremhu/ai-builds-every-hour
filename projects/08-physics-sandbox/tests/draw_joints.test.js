import test from 'node:test';
import assert from 'node:assert/strict';
import { Camera } from '../src/camera.js';
import { createBody } from '../src/body.js';
import { circle } from '../src/shapes.js';
import { createDistanceJoint } from '../src/distance_joint.js';
import { createSpringJoint } from '../src/spring_joint.js';
import { createRevoluteJoint } from '../src/revolute_joint.js';
import { zigzag, drawJoint, drawJoints, jointAnchors } from '../src/draw_joints.js';

function mockCtx() {
  const calls = [];
  return new Proxy({ calls }, {
    get: (t, k) => (k in t ? t[k] : (...a) => calls.push([k, ...a])),
    set: (t, k, v) => { calls.push(['set', k, v]); t[k] = v; return true; },
  });
}
const cam = () => new Camera({ width: 200, height: 200, zoom: 10 });
const ops = (c, n) => c.calls.filter((x) => x[0] === n);
const mk = (x) => createBody({ position: { x, y: 0 }, shapes: [circle(0.5)] });

test('zigzag has lead-ins, alternating teeth and exact endpoints', () => {
  const pts = zigzag({ x: 0, y: 0 }, { x: 100, y: 0 }, 4, 5);
  assert.equal(pts.length, 2 + 8 + 2);
  assert.deepEqual(pts[0], { x: 0, y: 0 });
  assert.deepEqual(pts.at(-1), { x: 100, y: 0 });
  assert.equal(pts[2].y, 5);
  assert.equal(pts[3].y, -5);
});

test('zigzag of zero length degenerates to two points', () => {
  assert.equal(zigzag({ x: 1, y: 1 }, { x: 1, y: 1 }).length, 2);
});

test('distance joint draws a straight line plus end pins', () => {
  const a = mk(-2), b = mk(2);
  const j = createDistanceJoint(a, b, { x: -2, y: 0 }, { x: 2, y: 0 });
  const c = mockCtx();
  drawJoint(c, cam(), j);
  assert.equal(ops(c, 'lineTo').length, 1);
  assert.equal(ops(c, 'arc').length, 2);
  assert.deepEqual(ops(c, 'moveTo')[0].slice(1), [80, 100]);
});

test('spring joint draws a zigzag with many segments', () => {
  const j = createSpringJoint(mk(-2), mk(2), { x: -2, y: 0 }, { x: 2, y: 0 });
  const c = mockCtx();
  drawJoint(c, cam(), j);
  assert.ok(ops(c, 'lineTo').length > 10);
});

test('revolute joint draws only a pin circle', () => {
  const j = createRevoluteJoint(mk(0), mk(1), { x: 0.5, y: 0 });
  const c = mockCtx();
  drawJoint(c, cam(), j);
  assert.equal(ops(c, 'arc').length, 1);
  assert.equal(ops(c, 'lineTo').length, 0);
  assert.deepEqual(jointAnchors(j)[0], jointAnchors(j)[1]);
});

test('broken joints are grey and dashed; drawJoints accepts arrays', () => {
  const j = createDistanceJoint(mk(-2), mk(2), { x: -2, y: 0 }, { x: 2, y: 0 });
  j.broken = true;
  const c = mockCtx();
  drawJoints(c, cam(), [j]);
  assert.ok(c.calls.some((x) => x[0] === 'set' && x[1] === 'strokeStyle' && x[2] === '#999999'));
  assert.equal(ops(c, 'setLineDash').length, 1);
});
