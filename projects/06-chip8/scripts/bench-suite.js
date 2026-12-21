#!/usr/bin/env node
// Usage: node scripts/bench-suite.js [--cycles N] [--rounds N] [--format text|md|json] [--baseline file.json]
// Benchmarks all built-in ROMs on the plain and cached engines; with --baseline, flags regressions (exit 1).
import { readFileSync } from 'node:fs';
import { runSuite, builtinSuiteRoms, textReport, markdownReport, jsonReport, compareToBaseline } from '../src/bench-suite.js';

const args = process.argv.slice(2);
const opt = (flag, dflt) => { const i = args.indexOf(flag); return i < 0 ? dflt : args.splice(i, 2)[1]; };
const cycles = Number(opt('--cycles', 100000));
const rounds = Number(opt('--rounds', 3));
const format = opt('--format', 'text');
const baselinePath = opt('--baseline', null);
const result = runSuite(builtinSuiteRoms(), { cycles, rounds });
console.log({ text: textReport, md: markdownReport, json: jsonReport }[format]?.(result) ?? textReport(result));
if (baselinePath) {
  const cmp = compareToBaseline(result, JSON.parse(readFileSync(baselinePath, 'utf8')));
  if (cmp.regressions.length) { console.error(`REGRESSIONS: ${cmp.regressions.join(', ')}`); process.exit(1); }
  console.error('no regressions vs baseline');
}
