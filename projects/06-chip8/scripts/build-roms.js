#!/usr/bin/env node
// Usage: node scripts/build-roms.js [--check]
// Assembles every built-in ROM into dist/*.ch8 (not committed) and writes roms/manifest.json (hashes of the ROM and of its golden frame).
// With --check it writes nothing and exits 1 if the committed manifest is out of date.
import { mkdirSync, writeFileSync, readFileSync, existsSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { buildAll, manifestOf } from './rom-build.js';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const out = join(root, 'roms');
const dist = join(root, 'dist');
const entries = buildAll();
const manifest = JSON.stringify(manifestOf(entries), null, 2) + '\n';
const path = join(out, 'manifest.json');

if (process.argv.includes('--check')) {
  const current = existsSync(path) ? readFileSync(path, 'utf8') : '';
  if (current !== manifest) { console.error('roms/manifest.json is out of date: run node scripts/build-roms.js'); process.exit(1); }
  console.log(`manifest OK (${entries.length} ROMs)`);
} else {
  mkdirSync(out, { recursive: true });
  mkdirSync(dist, { recursive: true });
  for (const e of entries) {
    writeFileSync(join(dist, e.file), e.bytes);
    console.log(`${e.file.padEnd(16)} ${String(e.size).padStart(5)} bytes  rom ${e.romHash}  frame ${e.frameHash}`);
  }
  writeFileSync(path, manifest);
  console.log(`wrote ${entries.length} ROMs + roms/manifest.json`);
}
