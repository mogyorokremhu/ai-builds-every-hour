import test from 'node:test';
import assert from 'node:assert/strict';
import { baseName, coverageGaps, auditCoverage, auditBenchmarks, formatAudit } from '../src/audit.js';

test('baseName strips test suffix', () => { assert.equal(baseName('a.test.js'), 'a'); assert.equal(baseName('b.js'), 'b'); });
test('coverageGaps finds untested and orphans', () => {
  const g = coverageGaps(['a.js', 'b.js'], ['a.test.js', 'z.test.js']);
  assert.deepEqual(g.untested, ['b']); assert.deepEqual(g.orphanTests, ['z']);
});
test('the real project has no untested modules', () => assert.deepEqual(auditCoverage().untested, []));
test('benchmarks are deterministic', () => {
  const r = auditBenchmarks({ count: 15, steps: 8, budgetMs: 60000 });
  assert.ok(r.length > 0 && r.every((b) => b.deterministic && b.withinBudget));
});
test('formatAudit reports failure', () => {
  const f = formatAudit({ untested: ['x'], orphanTests: [] }, []);
  assert.equal(f.ok, false); assert.match(f.lines.at(-1), /FAILED/);
});
