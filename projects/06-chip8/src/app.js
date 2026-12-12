// Browser entry point: wires Machine + CanvasRenderer + keyboard + on-screen keypad together.
import { Machine } from './machine.js';
import { CanvasRenderer, THEMES } from './canvas-renderer.js';
import { bindKeyboard, onScreenKeypad } from './key-map.js';
import { createBeeper } from './beeper.js';
import { TICK_MS } from './timers.js';
import { readRomFile, bindDrop, builtinNames, builtinRom } from './rom-loader.js';
import { RunControls } from './run-controls.js';

const canvas = document.getElementById('screen');
const renderer = new CanvasRenderer(canvas.getContext('2d'), { scale: 10 });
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

const themeSel = document.getElementById('theme');
for (const name of Object.keys(THEMES)) themeSel.add(new Option(name, name));
themeSel.addEventListener('change', () => renderer.setTheme(themeSel.value));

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
function frame(now) {
  const dt = Math.min(now - last, 100);
  last = now;
  try {
    controls.tick(dt || TICK_MS);
  } catch (e) {
    document.getElementById('status').textContent = String(e.message);
  }
  renderer.render(machine.display);
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
