import test from 'node:test';
import assert from 'node:assert/strict';
import { hashFloat, hashWorld, hex, recordHashes, verifyReplay } from '../src/state_hash.js';
import { createWorld, addBody } from '../src/world.js';
import { createBody, STATIC, applyImpulse } from '../src/body.js';
import { circle } from '../src/shapes.js';
import { mulberry32, range } from '../src/rng.js';

const scene = (seed = 7) => () => {
  const rng = mulberry32(seed), w = createWorld();
  for (let i = 0; i < 12; i++) {
    addBody(w, createBody({ shapes: [circle(0.5)], position: { x: range(rng, -5, 5), y: range(rng, 0, 10) }, linearVelocity: { x: range(rng, -2, 2), y: 0 }, angularVelocity: range(rng, -1, 1) }));
  }
  addBody(w, createBody({ type: STATIC, shapes: [circle(1)] }));
  return w;
};
const kick = (w, i) => { if (i % 30 === 0) applyImpulse(w.bodies[i % 12], { x: 1, y: 2 }); };

test('hashFloat is deterministic and treats -0 like 0', () => {
  assert.equal(hashFloat(1, 1.5), hashFloat(1, 1.5));
  assert.equal(hashFloat(1, -0), hashFloat(1, 0));
  assert.notEqual(hashFloat(1, 1.5), hashFloat(1, 1.5000000000000002));
});
test('hex pads to 8 digits', () => { assert.equal(hex(255), '000000ff'); });
test('same scene gives same hash, different seed differs', () => {
  assert.equal(hashWorld(scene(1)()), hashWorld(scene(1)()));
  assert.notEqual(hashWorld(scene(1)()), hashWorld(scene(2)()));
});
test('hash changes as the world steps', () => {
  const hs = recordHashes(scene()(), 10, 1 / 60);
  assert.equal(new Set(hs).size, 10);
});
test('hash ignores body array order', () => {
  const w = scene()(), h = hashWorld(w);
  w.bodies.reverse();
  assert.equal(hashWorld(w), h);
});
test('replay of 300 steps with scripted inputs is bit-identical', () => {
  const rec = recordHashes(scene()(), 300, 1 / 60, kick);
  assert.deepEqual(verifyReplay(scene(), rec, 1 / 60, kick), { ok: true, firstMismatch: -1 });
});
test('replay without the scripted inputs diverges at the first kick', () => {
  const rec = recordHashes(scene()(), 100, 1 / 60, kick);
  const r = verifyReplay(scene(), rec, 1 / 60);
  assert.equal(r.ok, false);
  assert.equal(r.firstMismatch, 0);
});
test('a one-ulp nudge is detected at the step it happens', () => {
  const rec = recordHashes(scene()(), 50, 1 / 60);
  const r = verifyReplay(scene(), rec, 1 / 60, (w, i) => { if (i === 20) w.bodies[3].v.x += 1e-12; });
  assert.equal(r.firstMismatch, 20);
});
