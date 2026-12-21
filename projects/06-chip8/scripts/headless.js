#!/usr/bin/env node
// Headless CHIP-8 runner: node scripts/headless.js pong --frames 120 --screen half --hash
import { runHeadless } from '../src/headless-cli.js';

const { code, stdout, stderr } = runHeadless(process.argv.slice(2));
if (stdout) process.stdout.write(stdout);
if (stderr) process.stderr.write(stderr);
process.exit(code);
