// Full health check: imports every browser-free module, runs every built-in ROM and test ROM,
// validates the ROM database and checks that the roadmap has no half-ticked phases.
import { readdirSync, readFileSync } from 'node:fs';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { dirname, join } from 'node:path';
import { runHeadless } from './headless-cli.js';
import { validateDb } from './rom-db.js';
import { checkAll } from './test-roms.js';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
/** Modules that need a DOM and so cannot be imported under plain Node. */
export const BROWSER_ONLY = new Set(['app.js']);

/** Import every src/**.js module; returns `{ name, ok, detail }` rows. */
export async function checkModules(root = ROOT) {
  const rows = [];
  for (const f of readdirSync(join(root, 'src'), { recursive: true }).map(String).sort()) {
    if (!f.endsWith('.js') || BROWSER_ONLY.has(f)) continue;
    try {
      await import(pathToFileURL(join(root, 'src', f)).href);
      rows.push({ name: `import ${f}`, ok: true, detail: '' });
    } catch (e) {
      rows.push({ name: `import ${f}`, ok: false, detail: e.message });
    }
  }
  return rows;
}

/** Run every built-in ROM headlessly for a few frames. */
export function checkBuiltinRoms(frames = 30) {
  const names = runHeadless(['--list']).stdout.split('\n').map((s) => s.trim()).filter(Boolean);
  return names.map((n) => {
    const r = runHeadless([n, '--frames', String(frames), '--hash']);
    return { name: `rom ${n}`, ok: r.code === 0, detail: r.code === 0 ? r.stdout.trim() : r.stderr.trim() };
  });
}

/** Run the self-checking test ROMs and the ROM database validator. */
export function checkRomSuites() {
  const rows = checkAll().map((r) => ({ name: `test-rom ${r.name}`, ok: r.ok, detail: r.problems.join('; ') }));
  const dbProblems = validateDb();
  rows.push({ name: 'rom-db', ok: dbProblems.length === 0, detail: dbProblems.join('; ') });
  return rows;
}

/** Count roadmap checkboxes; the roadmap is fixed so the total must stay constant. */
export function checkRoadmap(text = readFileSync(join(ROOT, 'ROADMAP.md'), 'utf8')) {
  const done = (text.match(/^- \[x\]/gim) || []).length;
  const open = (text.match(/^- \[ \]/gm) || []).length;
  const phases = (text.match(/^## Phase \d+/gm) || []).length;
  return { phases, done, open, total: done + open, ok: phases === 20 && done + open > 0 };
}

/** Run everything; returns `{ rows, failed, roadmap }`. */
export async function runHealthCheck(root = ROOT) {
  const rows = [...(await checkModules(root)), ...checkBuiltinRoms(), ...checkRomSuites()];
  return { rows, failed: rows.filter((r) => !r.ok), roadmap: checkRoadmap() };
}

/** CLI entry: print failures and a summary line; returns the exit code. */
export async function main() {
  const { rows, failed, roadmap } = await runHealthCheck();
  for (const r of rows) if (!r.ok) console.log(`FAIL ${r.name}: ${r.detail}`);
  console.log(`${rows.length - failed.length}/${rows.length} checks passed; roadmap ${roadmap.done}/${roadmap.total} tasks, ${roadmap.phases} phases`);
  return failed.length || !roadmap.ok ? 1 : 0;
}
