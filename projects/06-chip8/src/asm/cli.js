#!/usr/bin/env node
// Usage: node src/asm/cli.js prog.asm [-o prog.ch8] [--listing] [--origin 0x200]
import { readFileSync, writeFileSync } from 'node:fs';
import { diagnose, formatReport, formatListing } from './index.js';
import { parseNumber } from './tokenizer.js';

/** Parse argv (without node/script). */
export function parseArgs(argv) {
  const opts = { input: null, output: null, listing: false, origin: undefined };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '-o') opts.output = argv[++i];
    else if (a === '--listing') opts.listing = true;
    else if (a === '--origin') {
      const v = parseNumber(argv[++i] ?? '');
      if (v === null) throw new Error('--origin needs a number');
      opts.origin = v;
    } else if (a.startsWith('-')) throw new Error(`unknown option ${a}`);
    else opts.input = a;
  }
  if (!opts.input) throw new Error('usage: cli.js prog.asm [-o out.ch8] [--listing] [--origin N]');
  return opts;
}

/** Run the CLI; returns {code, stdout, stderr} so it can be tested. */
export function run(argv, read = (p) => readFileSync(p, 'utf8'), write = writeFileSync) {
  let opts;
  try { opts = parseArgs(argv); } catch (e) { return { code: 2, stdout: '', stderr: e.message }; }
  const source = read(opts.input);
  const d = diagnose(source, { origin: opts.origin });
  if (!d.ok) return { code: 1, stdout: '', stderr: formatReport(d.errors, source, opts.input) };
  const out = opts.output ?? opts.input.replace(/\.[^./]*$/, '') + '.ch8';
  write(out, d.result.bytes);
  const stdout = (opts.listing ? formatListing(d.result) + '\n' : '') + `wrote ${d.result.bytes.length} bytes to ${out}`;
  return { code: 0, stdout, stderr: '' };
}

if (process.argv[1] && import.meta.url === new URL(process.argv[1], 'file://').href) {
  const r = run(process.argv.slice(2));
  if (r.stdout) console.log(r.stdout);
  if (r.stderr) console.error(r.stderr);
  process.exit(r.code);
}
