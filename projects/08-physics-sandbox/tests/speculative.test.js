import test from 'node:test';
import assert from 'node:assert/strict';
import { closingSpeed, speculativeVelocity, needsSpeculative, stepCircleSpeculative, speculativeDetector } from '../src/speculative.js';
import { runStandardCases } from '../src/tunneling_suite.js';

const wall = { x: 10, y: 0, hx: 0.05, hy: 10 };

test('closingSpeed is positive when approaching along the normal', () => {
  assert.equal(closingSpeed({ x: 5, y: 0 }, { x: -1, y: 0 }), 5);
  assert.equal(closingSpeed({ x: -5, y: 0 }, { x: -1, y: 0 }), -5);
});

test('speculativeVelocity lets bodies close exactly the gap', () => {
  const r = speculativeVelocity({ x: 60, y: 3 }, { x: -1, y: 0 }, 0.5, 1 / 60);
  assert.ok(Math.abs(r.v.x - 30) < 1e-9);
  assert.equal(r.v.y, 3);
  assert.ok(r.removed > 0);
});

test('separating or slow bodies are not touched', () => {
  const a = speculativeVelocity({ x: -4, y: 0 }, { x: -1, y: 0 }, 0.1, 1 / 60);
  assert.equal(a.removed, 0);
  const b = speculativeVelocity({ x: 1, y: 0 }, { x: -1, y: 0 }, 5, 1 / 60);
  assert.equal(b.v.x, 1);
});

test('needsSpeculative only when the box is reachable this step', () => {
  assert.ok(needsSpeculative({ x: 9, y: 0 }, { x: 120, y: 0 }, 0.25, wall, 1 / 60));
  assert.ok(!needsSpeculative({ x: 0, y: 0 }, { x: 120, y: 0 }, 0.25, wall, 1 / 60));
});

test('a very fast circle stops at the wall instead of tunnelling', () => {
  const c = { p: { x: 0.37, y: 0 }, v: { x: 900, y: 0 }, r: 0.25 };
  for (let i = 0; i < 20; i++) stepCircleSpeculative(c, [wall], 1 / 60);
  assert.ok(c.p.x + c.r <= wall.x - wall.hx + 1e-6, `x=${c.p.x}`);
  assert.ok(Math.abs(c.v.x) < 1e-6);
});

test('restitution bounces the circle back', () => {
  const c = { p: { x: 9, y: 0 }, v: { x: 600, y: 0 }, r: 0.25 };
  for (let i = 0; i < 6; i++) stepCircleSpeculative(c, [wall], 1 / 60, { restitution: 0.5 });
  assert.ok(c.v.x < 0, `vx=${c.v.x}`);
});

test('speculativeDetector scores no tunnels on the standard cases', () => {
  const res = runStandardCases(speculativeDetector);
  assert.equal(res.rows.length, 5);
  assert.equal(res.tunnelCount, 0);
});
