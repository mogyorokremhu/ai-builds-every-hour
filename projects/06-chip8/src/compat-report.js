// Compatibility report: runs quirk detection + the rom-db hint for each ROM and renders the result
// as structured data, plain text, or a standalone HTML table (used by compat.html).
import { detectQuirks } from './quirk-detect.js';
import { BUILTIN_ROMS, builtinRom } from './rom-loader.js';
import { ROM_DB, lookup } from './rom-db.js';

/** Escape text for safe insertion into HTML. */
export function escapeHtml(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
}

/**
 * Analyse one ROM.
 * @returns {{name: string, size: number, recommended: string, confidence: string, sensitive: string[],
 *            dbQuirks: string|null, agrees: boolean|null, status: 'ok'|'review'|'mismatch'}}
 */
export function analyseRom(name, bytes, opts = {}) {
  const d = detectQuirks(bytes, opts);
  const info = lookup(name);
  const dbQuirks = info ? info.quirks : null;
  // A quirk-independent ROM runs identically under every preset, so any db preset agrees.
  const agrees = dbQuirks === null ? null : d.sensitive.length === 0 || dbQuirks === d.recommended;
  let status = 'ok';
  if (agrees === false) status = 'mismatch';
  else if (d.confidence === 'low') status = 'review';
  return { name, size: bytes.length, recommended: d.recommended, confidence: d.confidence, sensitive: d.sensitive, dbQuirks, agrees, status };
}

/** Build a report over `{name, bytes}` entries (defaults to every built-in ROM). */
export function buildReport(entries = Object.keys(BUILTIN_ROMS).map((n) => ({ name: n, bytes: builtinRom(n).bytes })), opts = {}) {
  const rows = entries.map((e) => analyseRom(e.name, e.bytes, opts));
  const tally = { ok: 0, review: 0, mismatch: 0 };
  for (const r of rows) tally[r.status]++;
  const byPreset = {};
  for (const r of rows) byPreset[r.recommended] = (byPreset[r.recommended] ?? 0) + 1;
  return { rows, tally, byPreset, total: rows.length, dbCoverage: rows.filter((r) => r.dbQuirks !== null).length };
}

/** Plain-text table. */
export function formatReportText(rep) {
  const head = `${'ROM'.padEnd(14)} ${'bytes'.padStart(5)} ${'preset'.padEnd(9)} ${'conf'.padEnd(6)} status   sensitive`;
  const lines = rep.rows.map((r) =>
    `${r.name.padEnd(14)} ${String(r.size).padStart(5)} ${r.recommended.padEnd(9)} ${r.confidence.padEnd(6)} ${r.status.padEnd(8)} ${r.sensitive.join(',') || '-'}`);
  const foot = `${rep.total} ROMs: ${rep.tally.ok} ok, ${rep.tally.review} review, ${rep.tally.mismatch} mismatch`;
  return [head, ...lines, foot].join('\n');
}

/** Standalone HTML fragment (a summary line plus a table); every dynamic value is escaped. */
export function renderReportHtml(rep) {
  const cls = { ok: 'ok', review: 'warn', mismatch: 'bad' };
  const rows = rep.rows.map((r) =>
    `<tr class="${cls[r.status]}"><td>${escapeHtml(r.name)}</td><td>${r.size}</td><td>${escapeHtml(r.recommended)}</td>` +
    `<td>${escapeHtml(r.dbQuirks ?? '—')}</td><td>${escapeHtml(r.confidence)}</td><td>${escapeHtml(r.sensitive.join(', ') || '—')}</td><td>${r.status}</td></tr>`).join('\n');
  const presets = Object.entries(rep.byPreset).map(([p, n]) => `${escapeHtml(p)}: ${n}`).join(' · ');
  return `<p class="summary">${rep.total} ROMs — ${rep.tally.ok} ok, ${rep.tally.review} need review, ${rep.tally.mismatch} mismatch with rom-db. Presets: ${presets || 'none'}.</p>\n` +
    `<table><thead><tr><th>ROM</th><th>Bytes</th><th>Detected</th><th>rom-db</th><th>Confidence</th><th>Quirk-sensitive</th><th>Status</th></tr></thead>\n<tbody>\n${rows}\n</tbody></table>`;
}

export const KNOWN_DB_ROMS = Object.keys(ROM_DB);
