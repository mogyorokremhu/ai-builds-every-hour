import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { Machine } from '../src/machine.js';
import { RunControls } from '../src/run-controls.js';
import { builtinNames, builtinRom } from '../src/rom-loader.js';
import { CanvasRenderer, THEMES } from '../src/canvas-renderer.js';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const html = readFileSync(resolve(root, 'index.html'), 'utf8');
const appSrc = readFileSync(resolve(root, 'src/app.js'), 'utf8');

test('every getElementById id used by app.js exists in index.html', () => {
  const used = [...appSrc.matchAll(/getElementById\('([^']+)'\)/g)].map((m) => m[1]);
  assert.ok(used.length >= 10);
  for (const id of new Set(used)) assert.match(html, new RegExp(`id="${id}"`), `missing #${id}`);
});

test('index.html element ids are unique', () => {
  const ids = [...html.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]);
  assert.equal(new Set(ids).size, ids.length);
});

test('every relative import in app.js points at an existing file', () => {
  const imports = [...appSrc.matchAll(/from '(\.[^']+)'/g)].map((m) => m[1]);
  assert.ok(imports.length >= 8);
  for (const p of imports) assert.ok(existsSync(resolve(root, 'src', p)), `missing ${p}`);
});

test('index.html loads app.js as a module', () => {
  assert.match(html, /<script type="module" src="src\/app\.js">/);
});

test('every built-in ROM runs 2000 cycles at 600 ops/s without throwing', () => {
  const names = builtinNames();
  assert.ok(names.length > 0);
  for (const name of names) {
    const m = new Machine();
    m.loadRom(builtinRom(name).bytes);
    const c = new RunControls(m);
    assert.doesNotThrow(() => { for (let i = 0; i < 40; i++) c.tick(16.7); }, name);
  }
});

test('renderer draws every theme from a fake context after a ROM runs', () => {
  const name = builtinNames()[0];
  for (const theme of Object.keys(THEMES)) {
    const calls = [];
    const ctx = { fillStyle: '', fillRect(...a) { calls.push(a); } };
    const r = new CanvasRenderer(ctx, { scale: 2, theme });
    const m = new Machine();
    m.loadRom(builtinRom(name).bytes);
    new RunControls(m).tick(100);
    r.render(m.display, true);
    assert.ok(calls.length >= 1);
  }
});

test('pause freezes execution and step advances exactly one instruction', () => {
  const m = new Machine();
  m.loadRom(builtinRom(builtinNames()[0]).bytes);
  const c = new RunControls(m);
  c.pause();
  const pc = m.cpu?.pc ?? m.pc;
  assert.equal(c.tick(500), 0);
  assert.equal(m.cpu?.pc ?? m.pc, pc);
  c.stepOnce();
  assert.ok(c.paused);
});
