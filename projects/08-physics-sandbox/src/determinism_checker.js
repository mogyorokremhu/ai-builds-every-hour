// Determinism checker UI (17.7): run a scene several times, compare per-step hashes, and present the result
// as a pass/fail report, a row list for a panel and a canvas strip showing where runs diverge.
import { recordHashes, hex } from './state_hash.js';

/**
 * Run `makeWorld()` `runs` times for `steps` steps and compare every run with the first.
 * @returns {{runs:number, steps:number, deterministic:boolean, divergences:{run:number, step:number}[], hashes:number[][]}}
 */
export function checkDeterminism(makeWorld, { runs = 3, steps = 120, dt = 1 / 60, before = null } = {}) {
  if (runs < 2) throw new RangeError('need at least 2 runs');
  const hashes = [];
  for (let r = 0; r < runs; r++) hashes.push(recordHashes(makeWorld(), steps, dt, before));
  const divergences = [];
  for (let r = 1; r < runs; r++) {
    const i = hashes[r].findIndex((h, k) => h !== hashes[0][k]);
    if (i >= 0) divergences.push({ run: r, step: i });
  }
  return { runs, steps, deterministic: divergences.length === 0, divergences, hashes };
}

/** Panel rows: [label, value] pairs summarising a check result. */
export function checkRows(result) {
  const rows = [
    ['Verdict', result.deterministic ? 'DETERMINISTIC' : 'DIVERGED'],
    ['Runs x steps', `${result.runs} x ${result.steps}`],
    ['Final hash', hex(result.hashes[0][result.steps - 1] ?? 0)],
  ];
  for (const d of result.divergences) rows.push([`Run ${d.run}`, `first mismatch at step ${d.step}`]);
  return rows;
}

/** Cell grid for drawing: cells[run][bucket] is true when that run matches run 0 across the bucket's steps. */
export function matchStrip(result, buckets = 40) {
  const per = Math.max(1, Math.ceil(result.steps / buckets));
  const n = Math.ceil(result.steps / per);
  return result.hashes.map((hs) => {
    const row = [];
    for (let b = 0; b < n; b++) {
      let ok = true;
      for (let i = b * per; i < Math.min(result.steps, (b + 1) * per); i++) if (hs[i] !== result.hashes[0][i]) ok = false;
      row.push(ok);
    }
    return row;
  });
}

/** Draw the match strip: green cells match run 0, red cells diverge. */
export function drawCheck(ctx, result, x, y, w, h, buckets = 40) {
  const strip = matchStrip(result, buckets);
  const cw = w / strip[0].length, ch = h / strip.length;
  strip.forEach((row, r) => row.forEach((ok, c) => {
    ctx.fillStyle = ok ? '#3c9a5f' : '#c44';
    ctx.fillRect(x + c * cw, y + r * ch, Math.max(1, cw - 1), Math.max(1, ch - 1));
  }));
}
