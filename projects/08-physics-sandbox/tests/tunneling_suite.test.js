import test from 'node:test';
import assert from 'node:assert/strict';
import { runTunnelCase, discreteDetector, sweptDetector, speedSweep, firstTunnelSpeed, runStandardCases, tunnelReport, discreteSafeTravel, distToWall } from '../src/tunneling_suite.js';

test('distToWall is zero inside and euclidean at corners', () => {
  const w = { x: 0, y: 0, hx: 1, hy: 1 };
  assert.equal(distToWall({ x: 0.5, y: 0.5 }, w), 0);
  assert.ok(Math.abs(distToWall({ x: 4, y: 5 }, w) - 5) < 1e-12);
});

test('slow ball is caught by discrete detection', () => {
  const r = runTunnelCase({ speed: 5, thickness: 1 });
  assert.equal(r.detected, true);
  assert.equal(r.tunneled, false);
});

test('bullet tunnels through a thin wall with discrete detection', () => {
  const r = runTunnelCase({ speed: 600, thickness: 0.02, r: 0.05 });
  assert.equal(r.tunneled, true);
});

test('swept detector catches every standard case', () => {
  const res = runStandardCases(sweptDetector);
  assert.equal(res.tunnelCount, 0);
});

test('discrete detector fails exactly the cases beyond safe travel', () => {
  const res = runStandardCases(discreteDetector);
  const byName = Object.fromEntries(res.rows.map((x) => [x.name, x.tunneled]));
  assert.equal(byName['just under safe travel'], false);
  assert.equal(byName['just over safe travel'], true);
  assert.ok(res.tunnelCount >= 3);
});

test('first tunnel speed matches the safe-travel threshold', () => {
  const speeds = Array.from({ length: 40 }, (_, i) => 10 + i * 10);
  const v = firstTunnelSpeed(speeds, { thickness: 0.5, r: 0.25 });
  assert.ok(v !== null);
  assert.ok(v / 60 > discreteSafeTravel(0.5, 0.25) * 0.8);
  assert.equal(firstTunnelSpeed(speeds, { thickness: 0.5, r: 0.25, detector: sweptDetector }), null);
  assert.equal(speedSweep([1, 2]).length, 2);
});

test('report lists one line per case', () => {
  assert.equal(tunnelReport(runStandardCases()).split('\n').length, 5);
});
