// Phase 20.5: final audit of tests and benchmarks. Pure helpers plus a CLI (`node src/audit.js`).
// Checks that every src module has a test file, and that benchmark scenes are deterministic and within a time budget.
import { readdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';
import { runBench, BENCH_SCENES } from './bench_scenes.js';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');

/** Strip the extension: 'aabb.js' -> 'aabb', 'aabb.test.js' -> 'aabb'. */
export const baseName = (f) => f.replace(/\.test\.js$/, '').replace(/\.js$/, '');

/** Pure: which source modules have no test, and which tests have no source module (allowing `prefix_*` grouping). */
export function coverageGaps(srcFiles, testFiles) {
  const tests = testFiles.filter((f) => f.endsWith('.test.js')).map(baseName);
  const srcs = srcFiles.filter((f) => f.endsWith('.js')).map(baseName);
  const testSet = new Set(tests), srcSet = new Set(srcs);
  return {
    untested: srcs.filter((s) => !testSet.has(s)).sort(),
    orphanTests: tests.filter((t) => !srcSet.has(t)).sort(),
  };
}

/** Audit the real directories. */
export const auditCoverage = (dir = root) => coverageGaps(readdirSync(join(dir, 'src')), readdirSync(join(dir, 'tests')));

/** Run each bench scene twice with the same seed; report determinism and whether it fits `budgetMs`. */
export function auditBenchmarks({ count = 40, steps = 30, budgetMs = 5000, scenes = Object.keys(BENCH_SCENES) } = {}) {
  return scenes.map((name) => {
    const a = runBench(name, { count, steps }), b = runBench(name, { count, steps });
    return { name, deterministic: a.hash === b.hash, hash: a.hash, ms: Math.min(a.ms, b.ms), withinBudget: Math.min(a.ms, b.ms) <= budgetMs };
  });
}

/** Summarise into a pass/fail report with lines. */
export function formatAudit(cov, bench) {
  const lines = [];
  lines.push(`untested modules: ${cov.untested.length ? cov.untested.join(', ') : 'none'}`);
  lines.push(`orphan tests: ${cov.orphanTests.length ? cov.orphanTests.join(', ') : 'none'}`);
  for (const b of bench) lines.push(`bench ${b.name.padEnd(8)} ${b.ms.toFixed(1).padStart(8)}ms ${b.deterministic ? 'deterministic' : 'NONDETERMINISTIC'}${b.withinBudget ? '' : ' OVER BUDGET'}`);
  const ok = cov.untested.length === 0 && bench.every((b) => b.deterministic && b.withinBudget);
  lines.push(ok ? 'AUDIT PASSED' : 'AUDIT FAILED');
  return { ok, lines };
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const { ok, lines } = formatAudit(auditCoverage(), auditBenchmarks());
  console.log(lines.join('\n'));
  process.exit(ok ? 0 : 1);
}
