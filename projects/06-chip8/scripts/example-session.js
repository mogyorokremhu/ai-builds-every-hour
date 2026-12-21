#!/usr/bin/env node
// node scripts/example-session.js — prints a scripted walkthrough of the whole toolchain.
import { runExampleSession } from '../src/example-session.js';

const { lines, verified, restored } = runExampleSession();
console.log(lines.join('\n'));
process.exit(verified && restored ? 0 : 1);
