// Browser entry point: wires Machine + CanvasRenderer + keyboard + on-screen keypad together.
import { Machine } from './machine.js';
import { CanvasRenderer, THEMES } from './canvas-renderer.js';
import { bindKeyboard, onScreenKeypad } from './key-map.js';
import { createBeeper } from './beeper.js';
import { TICK_MS } from './timers.js';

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
const CYCLES_PER_SECOND = 600;
function frame(now) {
  const dt = Math.min(now - last, 100);
  last = now;
  try {
    const n = Math.round((CYCLES_PER_SECOND * dt) / 1000);
    for (let i = 0; i < n; i++) machine.step();
    machine.advanceTime(dt || TICK_MS);
  } catch (e) {
    document.getElementById('status').textContent = String(e.message);
  }
  renderer.render(machine.display);
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
