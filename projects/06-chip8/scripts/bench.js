#!/usr/bin/env node
// Usage: node scripts/bench.js [--cycles N] [--rounds N] [rom name ...]
// Benchmarks built-in ROMs (all of them by default) and prints instructions per second.
import { BUILTIN_ROMS, builtinRom } from '../src/rom-loader.js';
import { benchmarkRom, formatIps, speedupOver } from '../src/benchmark.js';

const args = process.argv.slice(2);
const num = (flag, dflt) => { const i = args.indexOf(flag); if (i < 0) return dflt; const v = Number(args.splice(i, 2)[1]); return v; };
const cycles = num('--cycles', 200000);
const rounds = num('--rounds', 3);
const names = args.length ? args : Object.keys(BUILTIN_ROMS);
for (const name of names) {
  const { bytes } = builtinRom(name);
  const r = benchmarkRom(bytes, { cycles, rounds });
  console.log(`${name.padEnd(14)} median ${formatIps(r.median).padStart(7)} IPS  (min ${formatIps(r.min)}, max ${formatIps(r.max)})  = ${speedupOver(r.median).toFixed(0)}x a 500 Hz CHIP-8`);
}
