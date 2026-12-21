// Browser entry point: wires Machine + CanvasRenderer + keyboard + on-screen keypad together.
import { Machine } from './machine.js';
import { CanvasRenderer } from './canvas-renderer.js';
import { CrtEffect } from './crt.js';
import { SettingsStore, detectBackend } from './settings.js';
import { TouchPad, gamepadCells, hexCells, attachTouchPad } from './touch.js';
import { THEME_LIBRARY, themeNames, applyTheme } from './themes.js';
import { bindKeyboard, onScreenKeypad } from './key-map.js';
import { createBeeper } from './beeper.js';
import { TICK_MS } from './timers.js';
import { readRomFile, bindDrop, builtinNames, builtinRom } from './rom-loader.js';
import { RunControls } from './run-controls.js';
import { bindDebuggerPanel } from './debugger-panel.js';

const canvas = document.getElementById('screen');
const renderer = new CanvasRenderer(canvas.getContext('2d'), { scale: 10 });
const crt = new CrtEffect(renderer);
canvas.width = renderer.width;
canvas.height = renderer.height;

const machine = new Machine({ beeper: createBeeper() });
export { machine, renderer };

bindKeyboard(window, machine.keypad);

const pad = document.getElementById('keypad');
for (const { key, label, qwerty } of onScreenKeypad()) {
  const b = document.createElement('button');
  b.textContent = label;
  b.title = `keyboard: ${qwerty}`;
  const press = (e) => { e.preventDefault(); machine.keypad.press(key); };
  const release = () => machine.keypad.release(key);
  b.addEventListener('pointerdown', press);
  b.addEventListener('pointerup', release);
  b.addEventListener('pointerleave', release);
  pad.appendChild(b);
}

// Touch surface: full hex pad or compact gamepad, switchable for phones.
const touchEl = document.getElementById('touch');
const touchPad = new TouchPad(machine.keypad, gamepadCells(touchEl.clientWidth || 320, touchEl.clientHeight || 160));
touchPad.vibrate = (ms) => navigator.vibrate?.(ms);
attachTouchPad(touchEl, touchPad);
document.getElementById('touch-mode').addEventListener('change', (e) => {
  const w = touchEl.clientWidth || 320, h = touchEl.clientHeight || 160;
  touchPad.setCells(e.target.value === 'hex' ? hexCells(w, h) : gamepadCells(w, h));
});

const themeSel = document.getElementById('theme');
for (const name of themeNames()) themeSel.add(new Option(THEME_LIBRARY[name].label, name));
const settings = new SettingsStore(detectBackend());
const applyThemeName = (n) => applyTheme(renderer, n, THEME_LIBRARY[n].palette ? 'palette' : 'mono');
if (THEME_LIBRARY[settings.get('theme')]) { themeSel.value = settings.get('theme'); applyThemeName(themeSel.value); }
themeSel.addEventListener('change', () => { applyThemeName(themeSel.value); settings.set('theme', themeSel.value); });

const crtBox = document.getElementById('crt');
crtBox.checked = settings.get('crt');
crtBox.addEventListener('change', () => { crt.setEnabled(crtBox.checked); settings.set('crt', crtBox.checked); });
crt.setEnabled(crtBox.checked);

let last = performance.now();
const controls = new RunControls(machine);
export { controls };
const status = document.getElementById('status');
function loadRom({ name, bytes }) {
  machine.reset();
  machine.loadRom(bytes);
  controls.resume();
  status.textContent = `loaded ${name} (${bytes.length} bytes)`;
}
const romSel = document.getElementById('rom');
for (const n of builtinNames()) romSel.add(new Option(n, n));
romSel.addEventListener('change', () => { if (romSel.value) loadRom(builtinRom(romSel.value)); });
document.getElementById('file').addEventListener('change', async (e) => {
  try { loadRom(await readRomFile(e.target.files[0])); } catch (err) { status.textContent = err.message; }
});
bindDrop(document.body, loadRom, (err) => { status.textContent = err.message; });
const speedEl = document.getElementById('speed');
const showSpeed = () => { speedEl.textContent = `${controls.cyclesPerSecond} ops/s`; };
showSpeed();
const pauseBtn = document.getElementById('pause');
pauseBtn.addEventListener('click', () => { pauseBtn.textContent = controls.toggle() ? 'Resume' : 'Pause'; });
document.getElementById('step').addEventListener('click', () => { controls.stepOnce(); pauseBtn.textContent = 'Resume'; });
document.getElementById('slower').addEventListener('click', () => { controls.slower(); showSpeed(); });
document.getElementById('faster').addEventListener('click', () => { controls.faster(); showSpeed(); });
const panel = bindDebuggerPanel(machine, {
  out: document.getElementById('dbg'), bpInput: document.getElementById('bp'), bpToggle: document.getElementById('bp-toggle'),
  step: document.getElementById('dbg-step'), stepOver: document.getElementById('dbg-over'),
}, { onStep: () => { controls.pause(); pauseBtn.textContent = 'Resume'; } });
export { panel };
let sinceRefresh = 0;
function frame(now) {
  const dt = Math.min(now - last, 100);
  last = now;
  try {
    controls.tick(dt || TICK_MS);
  } catch (e) {
    document.getElementById('status').textContent = String(e.message);
  }
  crt.render(machine.display);
  sinceRefresh += dt;
  if (controls.paused ? sinceRefresh > 250 : sinceRefresh > 100) { sinceRefresh = 0; panel.refresh(); }
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
