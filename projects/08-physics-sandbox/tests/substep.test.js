import test from 'node:test';
import assert from 'node:assert/strict';
import { stepSubsteps, autoSubsteps, maxBodySpeed, stepAdaptive, substepDetector } from '../src/substep.js';
import { createWorld } from '../src/world.js';
import { runStandardCases, runTunnelCase } from '../src/tunneling_suite.js';

test('stepSubsteps advances time by dt and stepCount by n', () => {
  const w = createWorld();
  stepSubsteps(w, 1 / 60, 4);
  assert.ok(Math.abs(w.time - 1 / 60) < 1e-12);
  assert.equal(w.stepCount, 4);
});

test('stepSubsteps validates arguments and calls the hook', () => {
  const w = createWorld();
  assert.throws(() => stepSubsteps(w, 0, 2), RangeError);
  assert.throws(() => stepSubsteps(w, 0.1, 0), RangeError);
  assert.throws(() => stepSubsteps(w, 0.1, 1.5), RangeError);
  const seen = [];
  stepSubsteps(w, 0.1, 3, (i, n) => seen.push([i, n]));
  assert.deepEqual(seen, [[0, 3], [1, 3], [2, 3]]);
});

test('autoSubsteps picks the smallest n and clamps', () => {
  assert.equal(autoSubsteps(60, 1 / 60, 1), 1);
  assert.equal(autoSubsteps(600, 1 / 60, 1), 10);
  assert.equal(autoSubsteps(6000, 1 / 60, 1, 8), 8);
  assert.equal(autoSubsteps(0, 1 / 60, 1), 1);
  assert.throws(() => autoSubsteps(1, 1, 0), RangeError);
});

test('maxBodySpeed and stepAdaptive on a bare world', () => {
  const w = createWorld();
  assert.equal(maxBodySpeed(w), 0);
  assert.equal(stepAdaptive(w, 1 / 60, 1), 1);
  assert.equal(w.stepCount, 1);
});

test('substepDetector with n=1 equals discrete; enough substeps catch all standard cases', () => {
  const base = runStandardCases().tunnelCount;
  assert.equal(runStandardCases(substepDetector(1)).tunnelCount, base);
  assert.equal(runStandardCases(substepDetector(200)).tunnelCount, 0);
});

test('more substeps never tunnel where fewer did not', () => {
  const opts = { speed: 600, thickness: 0.02, r: 0.05 };
  assert.equal(runTunnelCase({ ...opts, detector: substepDetector(1) }).tunneled, true);
  assert.equal(runTunnelCase({ ...opts, detector: substepDetector(400) }).tunneled, false);
});
