// Usage: node scripts/economy-audit.mjs [seed ...]  — prints a 1000-day arbitrage-bot report.
import { runAudit, isRunaway } from '../src/economy/audit.js';

const seeds = process.argv.slice(2);
for (const seed of seeds.length ? seeds : ['audit', 'alpha', 'beta']) {
  const r = runAudit({ seed });
  console.log(`seed ${seed}: ${r.finalCredits} cr after ${r.days} days (${r.perDay.toFixed(1)}/day, ${r.trips} trips, ${r.idle} idle)`);
  console.log(`  profit/day by quarter: ${r.quarters.map((x) => x.toFixed(1)).join(' | ')}  runaway=${isRunaway(r)}`);
}
