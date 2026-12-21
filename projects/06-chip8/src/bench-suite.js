// Benchmark suite: runs every ROM through both execution engines (plain stepper and the basic-block
// decode cache) and builds comparable reports (text table, Markdown, JSON, baseline diff).
// The clock is injectable so reports are deterministic in tests.
import { Machine } from './machine.js';
import { BlockCache } from './decode-cache.js';
import { median, formatIps } from './benchmark.js';
import { BUILTIN_ROMS, builtinRom } from './rom-loader.js';

export const ENGINES = ['plain', 'cached'];

/** Run one ROM on one engine; returns { ran, ms, ips }. Halting on an unknown opcode is fine. */
export function timeEngine(rom, engine, cycles, now = () => performance.now()) {
  if (!ENGINES.includes(engine)) throw new RangeError(`unknown engine: ${engine}`);
  const m = new Machine({ quirks: 'default' });
  m.loadRom(rom);
  const cache = engine === 'cached' ? new BlockCache(m) : null;
  const start = m.cycles;
  const t0 = now();
  let ran = 0;
  try {
    if (cache) ran = cache.run(cycles);
    else while (ran < cycles) { m.step(); ran++; }
  } catch (e) {
    if (e.name !== 'UnknownOpcodeError') throw e;
    ran = m.cycles - start; // the cached engine loses its local count when it throws
  }
  const ms = Math.max(now() - t0, 1e-6);
  return { ran, ms, ips: (ran / ms) * 1000, hitRate: cache ? cache.hitRate : null };
}

/**
 * Benchmark ROMs on both engines.
 * @param {{name: string, bytes: Uint8Array}[]} roms
 * @param {{cycles?: number, rounds?: number, now?: () => number}} [opts]
 */
export function runSuite(roms, { cycles = 100000, rounds = 3, now } = {}) {
  if (!Number.isInteger(cycles) || cycles < 1) throw new RangeError('cycles must be a positive integer');
  if (!Number.isInteger(rounds) || rounds < 1) throw new RangeError('rounds must be a positive integer');
  const rows = roms.map(({ name, bytes }) => {
    const row = { name, size: bytes.length };
    for (const engine of ENGINES) {
      const samples = Array.from({ length: rounds }, () => timeEngine(bytes, engine, cycles, now));
      row[engine] = { ips: median(samples.map((s) => s.ips)), ran: samples[0].ran, hitRate: samples[0].hitRate };
    }
    row.speedup = row.cached.ips / row.plain.ips;
    return row;
  });
  const geo = Math.exp(rows.reduce((a, r) => a + Math.log(r.speedup), 0) / (rows.length || 1));
  return { cycles, rounds, rows, geomeanSpeedup: rows.length ? geo : 1 };
}

/** All built-in ROMs as suite input. */
export const builtinSuiteRoms = () => Object.keys(BUILTIN_ROMS).map((name) => ({ name, bytes: builtinRom(name).bytes }));

/** Fixed-width text report. */
export function textReport(result) {
  const lines = [`CHIP-8 benchmark — ${result.cycles} cycles x ${result.rounds} rounds (median)`];
  lines.push(`${'rom'.padEnd(14)}${'plain'.padStart(9)}${'cached'.padStart(9)}${'speedup'.padStart(9)}${'hit%'.padStart(7)}`);
  for (const r of result.rows) {
    const hit = r.cached.hitRate == null ? '-' : (r.cached.hitRate * 100).toFixed(1);
    lines.push(`${r.name.padEnd(14)}${formatIps(r.plain.ips).padStart(9)}${formatIps(r.cached.ips).padStart(9)}${`${r.speedup.toFixed(2)}x`.padStart(9)}${hit.padStart(7)}`);
  }
  lines.push(`geometric mean speedup: ${result.geomeanSpeedup.toFixed(2)}x`);
  return lines.join('\n');
}

/** Markdown table report. */
export function markdownReport(result) {
  const out = [`## CHIP-8 benchmark`, '', `${result.cycles} cycles x ${result.rounds} rounds, median instructions/second.`, '',
    '| ROM | Size | Plain | Cached | Speedup | Cache hit |', '|---|---:|---:|---:|---:|---:|'];
  for (const r of result.rows) {
    const hit = r.cached.hitRate == null ? '-' : `${(r.cached.hitRate * 100).toFixed(1)}%`;
    out.push(`| ${r.name} | ${r.size} | ${formatIps(r.plain.ips)} | ${formatIps(r.cached.ips)} | ${r.speedup.toFixed(2)}x | ${hit} |`);
  }
  out.push('', `**Geometric mean speedup:** ${result.geomeanSpeedup.toFixed(2)}x`);
  return out.join('\n');
}

/** Stable JSON (rounded numbers) suitable for saving as a baseline. */
export function jsonReport(result) {
  const r0 = Math.round;
  return JSON.stringify({
    cycles: result.cycles, rounds: result.rounds, geomeanSpeedup: Number(result.geomeanSpeedup.toFixed(3)),
    rows: result.rows.map((r) => ({ name: r.name, size: r.size, plainIps: r0(r.plain.ips), cachedIps: r0(r.cached.ips), speedup: Number(r.speedup.toFixed(3)) })),
  }, null, 2);
}

/**
 * Compare a result to a saved baseline (parsed jsonReport). A ROM regresses when its cached IPS fell
 * by more than `tolerance` (fraction). ROMs missing from either side are listed separately.
 */
export function compareToBaseline(result, baseline, tolerance = 0.2) {
  const base = new Map(baseline.rows.map((r) => [r.name, r]));
  const changes = [];
  const added = [];
  for (const r of result.rows) {
    const b = base.get(r.name);
    if (!b) { added.push(r.name); continue; }
    const ratio = r.cached.ips / b.cachedIps;
    changes.push({ name: r.name, ratio, regression: ratio < 1 - tolerance, improvement: ratio > 1 + tolerance });
    base.delete(r.name);
  }
  return { changes, added, removed: [...base.keys()], regressions: changes.filter((c) => c.regression).map((c) => c.name) };
}
