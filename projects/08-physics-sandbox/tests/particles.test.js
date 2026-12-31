import test from 'node:test';
import assert from 'node:assert/strict';
import { createEmitter, setColliders, stepEmitter, particleAlpha, aliveCount } from '../src/particles.js';

const run = (em, secs, dt = 0.01) => { for (let i = 0; i < secs / dt; i++) stepEmitter(em, dt); };

test('spawns roughly rate * time particles', () => {
  const em = createEmitter({ rate: 20, life: 100 });
  run(em, 1);
  assert.ok(Math.abs(em.spawned - 20) <= 1);
});
test('particles die after their life', () => {
  const em = createEmitter({ rate: 10, life: 0.5 });
  run(em, 3);
  assert.ok(aliveCount(em) <= 6);
});
test('max cap is respected', () => {
  const em = createEmitter({ rate: 1000, life: 100, max: 50 });
  run(em, 1);
  assert.equal(aliveCount(em), 50);
});
test('floor stops particles from falling through', () => {
  const em = createEmitter({ angle: -Math.PI / 2, spread: 0, speed: 2, life: 10, y: 1 });
  setColliders(em, { floorY: 0 });
  run(em, 3);
  assert.ok(em.particles.every((p) => p.y >= em.radius - 1e-9));
  assert.ok(em.bounces > 0);
});
test('walls keep particles inside', () => {
  const em = createEmitter({ angle: 0, spread: 1, speed: 6, life: 10, gravity: 0 });
  setColliders(em, { walls: [-1, 1] });
  run(em, 2);
  assert.ok(em.particles.every((p) => Math.abs(p.x) <= 1));
});
test('circle collider pushes particles out', () => {
  const em = createEmitter({ x: 0, y: 2, angle: -Math.PI / 2, spread: 0, speed: 1, life: 10 });
  setColliders(em, { circles: [{ x: 0, y: 0, r: 0.5 }] });
  run(em, 3);
  assert.ok(em.particles.every((p) => Math.hypot(p.x, p.y) >= 0.5 + em.radius - 1e-6));
});
test('same seed gives identical output', () => {
  const a = createEmitter({ seed: 7 }), b = createEmitter({ seed: 7 });
  run(a, 1); run(b, 1);
  assert.deepEqual(a.particles, b.particles);
});
test('alpha fades and bad options throw', () => {
  const em = createEmitter({ life: 2 });
  assert.equal(particleAlpha(em, { age: 1 }), 0.5);
  assert.throws(() => createEmitter({ life: 0 }), RangeError);
});
