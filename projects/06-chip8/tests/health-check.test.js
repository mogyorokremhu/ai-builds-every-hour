import test from 'node:test';
import assert from 'node:assert/strict';
import { checkModules, checkBuiltinRoms, checkRomSuites, checkRoadmap, runHealthCheck } from '../src/health-check.js';

test('every browser-free module imports', async () => {
  const rows = await checkModules();
  assert.ok(rows.length > 40);
  assert.deepEqual(rows.filter((r) => !r.ok), []);
});

test('built-in ROMs all run headlessly', () => {
  const rows = checkBuiltinRoms(10);
  assert.ok(rows.length >= 12);
  assert.deepEqual(rows.filter((r) => !r.ok), []);
});

test('test ROMs and rom db pass', () => {
  assert.deepEqual(checkRomSuites().filter((r) => !r.ok), []);
});

test('roadmap shape is checked', () => {
  const ok = '## Phase 1 — a\n- [x] a\n- [ ] b\n' + Array.from({ length: 19 }, (_, i) => `## Phase ${i + 2} — x\n- [ ] t\n`).join('');
  assert.deepEqual(checkRoadmap(ok), { phases: 20, done: 1, open: 20, total: 21, ok: true });
  assert.equal(checkRoadmap('## Phase 1\n- [x] a\n').ok, false);
});

test('full run reports no failures', async () => {
  const r = await runHealthCheck();
  assert.equal(r.failed.length, 0);
  assert.equal(r.roadmap.phases, 20);
});
