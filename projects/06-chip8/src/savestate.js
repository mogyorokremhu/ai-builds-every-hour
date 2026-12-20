// Save states: serialize the whole machine to a compact JSON-safe object and restore it later.
import { MEMORY_SIZE } from './memory.js';
import { STACK_DEPTH } from './cpu-state.js';
import { WIDTH, HEIGHT, HIRES_WIDTH, HIRES_HEIGHT } from './display.js';

export const SAVE_VERSION = 1;

const toHex = (bytes) => Array.from(bytes, (b) => b.toString(16).padStart(2, '0')).join('');
const fromHex = (s, len, what) => {
  if (typeof s !== 'string' || s.length !== len * 2 || /[^0-9a-f]/.test(s)) throw new Error(`save state: bad ${what}`);
  const out = new Uint8Array(len);
  for (let i = 0; i < len; i++) out[i] = parseInt(s.slice(i * 2, i * 2 + 2), 16);
  return out;
};

/** Capture everything needed to resume: memory, CPU, display, keys, timers and flags. */
export function saveState(machine) {
  const { cpu, timers, display, keypad } = machine;
  return {
    version: SAVE_VERSION,
    memory: toHex(machine.memory.bytes),
    cpu: { V: Array.from(cpu.V), I: cpu.I, pc: cpu.pc, sp: cpu.sp, stack: Array.from(cpu.stack) },
    hires: display.hires,
    display: toHex(display.pixels),
    plane1: toHex(display.planes[1]),
    planeMask: display.plane,
    keys: keypad.mask(),
    flags: Array.from(machine.flags),
    halted: !!machine.halted,
    audio: machine.audio.toJSON(),
    timers: { delay: timers.delay, sound: timers.sound, carryMs: timers.carryMs },
    waitingForKey: machine.waitingForKey,
    vblank: machine.vblank,
    cycles: machine.cycles,
    quirks: { ...machine.quirks },
  };
}

/** Validate a save object, throwing on anything malformed before the machine is touched. */
export function validateState(s) {
  if (!s || typeof s !== 'object') throw new Error('save state: not an object');
  if (s.version !== SAVE_VERSION) throw new Error(`save state: unsupported version ${s.version}`);
  const mem = fromHex(s.memory, MEMORY_SIZE, 'memory');
  const px = fromHex(s.display, s.hires ? HIRES_WIDTH * HIRES_HEIGHT : WIDTH * HEIGHT, 'display');
  const c = s.cpu;
  if (!c || !Array.isArray(c.V) || c.V.length !== 16 || !Array.isArray(c.stack) || c.stack.length !== STACK_DEPTH) throw new Error('save state: bad cpu');
  if (!(c.sp >= 0 && c.sp <= STACK_DEPTH) || !(c.pc >= 0 && c.pc < MEMORY_SIZE) || !(c.I >= 0 && c.I <= 0xffff)) throw new Error('save state: bad cpu');
  if (!s.timers || !(s.timers.delay >= 0 && s.timers.sound >= 0)) throw new Error('save state: bad timers');
  return { mem, px };
}

/** Restore a previously saved state into `machine` (same machine or a fresh one). */
export function loadState(machine, s) {
  const { mem, px } = validateState(s);
  machine.memory.bytes.set(mem);
  machine.cpu.V.set(s.cpu.V);
  machine.cpu.I = s.cpu.I;
  machine.cpu.pc = s.cpu.pc;
  machine.cpu.sp = s.cpu.sp;
  machine.cpu.stack.set(s.cpu.stack);
  if (machine.display.hires !== !!s.hires) machine.display.setHires(!!s.hires);
  machine.display.pixels.set(px);
  machine.display.planes[1].fill(0);
  if (typeof s.plane1 === 'string' && s.plane1.length === px.length * 2) machine.display.planes[1].set(fromHex(s.plane1, px.length, 'plane1'));
  machine.display.plane = Number.isInteger(s.planeMask) ? s.planeMask & 3 : 1;
  machine.display.dirty = true;
  if (Array.isArray(s.flags) && s.flags.length === 16) machine.flags.set(s.flags);
  machine.halted = !!s.halted;
  machine.audio.restore(s.audio);
  machine.keypad.clear();
  for (let k = 0; k < 16; k++) if (s.keys & (1 << k)) machine.keypad.press(k);
  Object.assign(machine.timers, { delay: s.timers.delay, sound: s.timers.sound, carryMs: s.timers.carryMs || 0 });
  machine.waitingForKey = !!s.waitingForKey;
  machine.vblank = !!s.vblank;
  machine.cycles = s.cycles | 0;
  if (s.quirks) machine.setQuirks(s.quirks);
  machine.beeper.set(machine.timers.beeping);
  return machine;
}

export const stringifyState = (machine) => JSON.stringify(saveState(machine));
export const parseState = (text) => JSON.parse(text);
