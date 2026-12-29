import test from 'node:test';
import assert from 'node:assert/strict';
import { validateScene, assertScene, SCENE_VERSION, SCHEMA } from '../src/scene_schema.js';

const good = () => ({
  version: 1, gravity: { x: 0, y: -9.8 },
  bodies: [
    { id: 0, type: 'static', position: { x: 0, y: 0 }, shapes: [{ type: 'box', hx: 5, hy: 0.5 }] },
    { id: 1, type: 'dynamic', position: { x: 0, y: 3 }, angle: 0.3, shapes: [{ type: 'circle', r: 0.5, density: 2 }, { type: 'polygon', verts: [{ x: 0, y: 0 }, { x: 1, y: 0 }, { x: 0, y: 1 }] }] },
  ],
  joints: [{ type: 'revolute', bodyA: 0, bodyB: 1, anchor: { x: 0, y: 1 } }],
});

test('a well-formed scene validates', () => {
  const r = validateScene(good());
  assert.deepEqual(r, { ok: true, errors: [] });
  assert.equal(assertScene(good()).version, SCENE_VERSION);
  assert.ok(SCHEMA.bodies.type.includes('dynamic'));
});

test('non-objects and missing version are rejected without throwing', () => {
  for (const v of [null, 5, 'x', []]) assert.equal(validateScene(v).ok, false);
  const s = good(); delete s.version;
  assert.match(validateScene(s).errors[0], /version/);
  s.version = 99;
  assert.match(validateScene(s).errors[0], /newer/);
});

test('body problems are reported with paths', () => {
  const s = good();
  s.bodies[1].id = 0; s.bodies[1].type = 'ghost'; s.bodies[1].position = { x: NaN, y: 0 };
  s.bodies[0].shapes[0].hx = -1;
  const e = validateScene(s).errors.join('\n');
  assert.match(e, /bodies\[1\]\.id: duplicate id 0/);
  assert.match(e, /bodies\[1\]\.type/);
  assert.match(e, /bodies\[1\]\.position/);
  assert.match(e, /bodies\[0\]\.shapes\[0\]\.hx/);
});

test('shape and joint checks', () => {
  const s = good();
  s.bodies[1].shapes = [{ type: 'polygon', verts: [{ x: 0, y: 0 }] }, { type: 'blob' }, { type: 'circle', r: 0 }];
  s.joints = [{ type: 'revolute', bodyA: 1, bodyB: 1 }, { type: 'weld', bodyA: 0, bodyB: 42 }, { type: 'glue', bodyA: 0, bodyB: 1 }];
  const e = validateScene(s).errors.join('\n');
  assert.match(e, /verts: need at least 3/);
  assert.match(e, /unknown shape type "blob"/);
  assert.match(e, /radius must be > 0/);
  assert.match(e, /bodyA and bodyB must differ/);
  assert.match(e, /no body with id 42/);
  assert.match(e, /unknown joint type "glue"/);
  assert.throws(() => assertScene(s), /invalid scene/);
});

test('joints are optional', () => {
  const s = good(); delete s.joints;
  assert.equal(validateScene(s).ok, true);
});
