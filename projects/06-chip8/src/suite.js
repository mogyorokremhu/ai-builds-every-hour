// Community-style test-ROM suites: a ROM reports one result byte per sub-test (1 = pass, 0 = fail)
// into a result area; the runner executes it under every quirk preset and compares the bytes
// against what each preset is *supposed* to produce.
import { runRom } from './rom-runner.js';
import { PRESETS } from './quirks.js';

/** Where the built-in self-check ROM writes its result bytes (one per test). */
export const RESULT_BASE = 0xe00;
const START = 0x200;

/**
 * Define a suite.
 * @param {{name: string, rom: Uint8Array, resultBase?: number, maxCycles?: number,
 *          tests: Array<{name: string, expected?: (q: object) => boolean}>}} def
 * `expected(quirks)` says whether the test should report pass under those quirks (default: always pass).
 */
export function defineSuite(def) {
  if (!def.name || !def.rom || !Array.isArray(def.tests)) throw new TypeError('suite needs name, rom and tests');
  return { resultBase: RESULT_BASE, maxCycles: 20000, ...def };
}

const words = (ws) => Uint8Array.from(ws.flatMap((w) => [w >> 8, w & 0xff]));

/** Build the built-in self-checking ROM. Each test: setup, V0=0, SNE Vr,val (skips on mismatch), V0=1, store V0. */
function buildSelfCheck() {
  const ws = [0x00e0]; // clear screen
  const tests = [];
  const pc = () => START + ws.length * 2;
  const record = (name, expected) => {
    const slot = tests.length;
    ws.push(0xa000 | (RESULT_BASE + slot), 0xf055);
    tests.push({ name, expected });
  };
  /** Straight-line test: setup words, then compare register `reg` with `val`. */
  const simple = (name, setup, reg, val, expected) => {
    ws.push(...setup, 0x6000, 0x4000 | (reg << 8) | val, 0x6001);
    record(name, expected);
  };
  const alu = (a, b, op) => [0x6400 | a, 0x6500 | b, 0x8450 | op];

  simple('add sets carry', alu(0xff, 1, 4), 0xf, 1);
  simple('add wraps to 0', alu(0xff, 1, 4), 4, 0);
  simple('sub without borrow sets VF', alu(5, 3, 5), 0xf, 1);
  simple('sub with borrow clears VF', alu(3, 5, 5), 0xf, 0);
  simple('subn result', alu(3, 5, 7), 4, 2);
  simple('shr shifts Vy (cosmac)', alu(0x81, 6, 6), 4, 3, (q) => q.shiftUsesVy);
  simple('shl shifts Vx in place', alu(0x81, 6, 0xe), 4, 2, (q) => !q.shiftUsesVy);
  simple(
    'Fx55 leaves I unchanged',
    [0x6001, 0x6102, 0x6203, 0x6304, 0xa3f0, 0xf355, 0xf165],
    1, 2, (q) => !q.loadStoreIncrementsI,
  );
  // Bnnn vs BXnn: with V0=2 and Vx=6 the normal jump lands at q0+4 (V4=1), the quirk jump at q0+8 (V4=2).
  {
    const x = ((pc() + 8) >> 8) & 0xf; // high nibble of the target picks the Vx the quirk adds
    ws.push(0x6400, 0x6002, 0x6000 | (x << 8) | 6);
    const q0 = pc();
    if (((q0 + 2) >> 8) !== x) throw new Error('jump test straddles a page boundary');
    const out = 0x1000 | (q0 + 12);
    ws.push(0xb000 | (q0 + 2), out, 0x6401, out, 0x6402, out);
    simple('Bnnn jumps with Vx', [], 4, 2, (q) => q.jumpWithVx);
  }
  // Sprite wrap: two 0xFF draws collide only if the first wrapped around the right edge.
  simple(
    'sprites wrap at the edge',
    [0x00e0, 0x60ff, 0xa3f0, 0xf055, 0x643e, 0x6500, 0xd451, 0x6400, 0xd451],
    0xf, 1, (q) => q.wrapSprites,
  );
  simple('draw collision sets VF', [0x00e0, 0x60ff, 0xa3f0, 0xf055, 0x6400, 0x6500, 0xd451, 0xd451], 0xf, 1);
  ws.push(0x1000 | pc()); // halt: jump to self
  return defineSuite({ name: 'self-check', rom: words(ws), tests });
}

export const SELF_CHECK = buildSelfCheck();

/**
 * Run one suite under one quirk preset (or custom quirk object).
 * @returns {{suite: string, preset: string, reason: string, results: object[], passed: number, total: number, ok: boolean}}
 */
export function runSuite(suite, preset = 'default') {
  const quirks = typeof preset === 'string' ? PRESETS[preset] : preset;
  const r = runRom(suite.rom, { quirks: preset, maxCycles: suite.maxCycles });
  const results = suite.tests.map((t, i) => {
    const actual = r.machine.memory.read(suite.resultBase + i) === 1;
    const expected = t.expected ? Boolean(t.expected(quirks)) : true;
    return { name: t.name, actual, expected, ok: actual === expected };
  });
  const passed = results.filter((x) => x.ok).length;
  const label = typeof preset === 'string' ? preset : 'custom';
  return { suite: suite.name, preset: label, reason: r.reason, results, passed, total: results.length, ok: r.reason === 'halt' && passed === results.length };
}

/** Run every suite under every preset. */
export function runSuites(suites = [SELF_CHECK], presets = Object.keys(PRESETS)) {
  return suites.flatMap((s) => presets.map((p) => runSuite(s, p)));
}

/** Plain-text matrix: one line per (suite, preset) with a pass count and the names of failing tests. */
export function formatSuiteReport(runs) {
  return runs
    .map((r) => {
      const bad = r.results.filter((x) => !x.ok).map((x) => x.name);
      const tail = r.reason !== 'halt' ? ` [${r.reason}]` : bad.length ? ` FAIL: ${bad.join('; ')}` : '';
      return `${r.ok ? 'PASS' : 'FAIL'} ${r.suite.padEnd(12)} ${r.preset.padEnd(10)} ${r.passed}/${r.total}${tail}`;
    })
    .join('\n');
}
