import test from 'node:test';
import assert from 'node:assert/strict';
import { circleBoxGap, circleBoxTOI, circleCircleTOI, toiDetector, advanceToImpact, circleBoxNormal } from '../src/toi.js';
import { runStandardCases, runTunnelCase, discreteDetector } from '../src/tunneling_suite.js';

const wall = { x: 10, y: 0, hx: 0.05, hy: 10 };

test('circleBoxGap is signed distance between surfaces', () => {
  assert.ok(Math.abs(circleBoxGap({ x: 5, y: 0 }, 0.25, wall) - (4.95 - 0.25)) < 1e-12);
  assert.ok(circleBoxGap({ x: 10, y: 0 }, 0.25, wall) < 0);
});

test('TOI finds the first touch of a very fast circle', () => {
  const r = circleBoxTOI({ x: 0, y: 0 }, { x: 40, y: 0 }, 0.25, wall);
  assert.ok(r.hit);
  assert.ok(Math.abs(r.t * 40 - (10 - 0.05 - 0.25)) < 1e-3);
  assert.ok(r.normal.x < -0.99);
});

test('TOI reports no hit when the path misses or stops short', () => {
  assert.equal(circleBoxTOI({ x: 0, y: 0 }, { x: 5, y: 0 }, 0.25, wall).hit, false);
  assert.equal(circleBoxTOI({ x: 0, y: 30 }, { x: 40, y: 30 }, 0.25, wall).hit, false);
  assert.equal(circleBoxTOI({ x: 1, y: 1 }, { x: 1, y: 1 }, 0.25, wall).hit, false);
});

test('TOI at t=0 when already touching', () => {
  const r = circleBoxTOI({ x: 9.8, y: 0 }, { x: 12, y: 0 }, 0.25, wall);
  assert.ok(r.hit && r.t === 0);
});

test('grazing a box corner is detected', () => {
  const r = circleBoxTOI({ x: 0, y: 10.2 }, { x: 20, y: 10.2 }, 0.25, wall);
  assert.ok(r.hit);
});

test('circleBoxNormal falls back when centre is inside', () => {
  assert.deepEqual(circleBoxNormal({ x: 10, y: 0 }, wall), { x: 1, y: 0 });
});

test('circle-circle TOI matches the analytic head-on result', () => {
  const r = circleCircleTOI({ x: 0, y: 0 }, { x: 10, y: 0 }, 1, { x: 10, y: 0 }, { x: 0, y: 0 }, 1);
  assert.ok(r.hit);
  assert.ok(Math.abs(r.t - 0.4) < 1e-12);
  assert.equal(circleCircleTOI({ x: 0, y: 0 }, { x: 1, y: 0 }, 1, { x: 10, y: 0 }, { x: 10, y: 0 }, 1).hit, false);
  assert.equal(circleCircleTOI({ x: 0, y: 0 }, { x: -5, y: 0 }, 1, { x: 10, y: 0 }, { x: 10, y: 0 }, 1).hit, false);
});

test('TOI detector never tunnels in the standard suite', () => {
  assert.equal(runStandardCases(toiDetector).tunnelCount, 0);
  assert.ok(runStandardCases(discreteDetector).tunnelCount > 0);
  assert.equal(runTunnelCase({ speed: 5000, thickness: 0.02, detector: toiDetector }).tunneled, false);
});

test('advanceToImpact stops just before the surface', () => {
  const { pos, toi } = advanceToImpact({ x: 0, y: 0 }, { x: 40, y: 0 }, 0.25, wall);
  assert.ok(toi.hit);
  assert.ok(circleBoxGap(pos, 0.25, wall) >= 0);
  assert.ok(circleBoxGap(pos, 0.25, wall) < 0.01);
});
