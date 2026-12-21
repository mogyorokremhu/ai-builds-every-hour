#!/usr/bin/env node
// node scripts/check-all.js — module imports, built-in ROMs, test ROMs, ROM db, roadmap shape.
import { main } from '../src/health-check.js';

process.exit(await main());
