// Deterministic input recording and replay.
// A recording is a list of key-mask changes keyed by frame number, plus the settings needed to
// reproduce a run exactly (quirks, cycles per frame). Replaying it on a fresh Machine yields the same state.
import { Machine } from './machine.js';
import { TICK_MS } from './timers.js';

export const REPLAY_VERSION = 1;

/** FNV-1a hash of the machine state that matters for equivalence (registers, memory, display, timers). */
export function stateHash(m) {
  let h = 0x811c9dc5;
  const mix = (b) => { h ^= b & 0xff; h = Math.imul(h, 0x01000193) >>> 0; };
  for (const v of m.cpu.V) mix(v);
  mix(m.cpu.I); mix(m.cpu.I >> 8); mix(m.cpu.pc); mix(m.cpu.pc >> 8); mix(m.cpu.sp);
  mix(m.timers.delay);
  for (const b of m.memory.bytes) mix(b);
  for (const p of m.display.pixels) mix(p ? 1 : 0);
  return h.toString(16).padStart(8, '0');
}

/** Records keypad changes frame by frame. Call `frame(n, keypad)` once per frame before running its cycles. */
export class InputRecorder {
  constructor({ quirks = 'default', cyclesPerFrame = 12 } = {}) {
    this.quirks = quirks;
    this.cyclesPerFrame = cyclesPerFrame;
    this.events = []; // [frame, mask]
    this.lastMask = 0;
    this.frames = 0;
  }

  frame(n, keypad) {
    const mask = keypad.mask();
    if (mask !== this.lastMask) { this.events.push([n, mask]); this.lastMask = mask; }
    this.frames = Math.max(this.frames, n + 1);
  }

  finish(machine = null) {
    return {
      version: REPLAY_VERSION, quirks: this.quirks, cyclesPerFrame: this.cyclesPerFrame,
      frames: this.frames, events: this.events.map((e) => [...e]),
      hash: machine ? stateHash(machine) : null,
    };
  }
}

/** Serialize a recording to compact text: a header line, then `frame:HEXMASK` tokens. */
export function serializeReplay(rec) {
  const q = typeof rec.quirks === 'string' ? rec.quirks : JSON.stringify(rec.quirks);
  const head = `CH8REPLAY ${rec.version} quirks=${q} cpf=${rec.cyclesPerFrame} frames=${rec.frames} hash=${rec.hash ?? '-'}`;
  const body = rec.events.map(([f, m]) => `${f}:${m.toString(16)}`).join(' ');
  return `${head}\n${body}\n`;
}

/** Parse the text form back into a recording. Throws on a malformed file. */
export function parseReplay(text) {
  const [head, body = ''] = String(text).trim().split('\n');
  const m = /^CH8REPLAY (\d+) quirks=(\S+) cpf=(\d+) frames=(\d+) hash=(\S+)$/.exec(head ?? '');
  if (!m) throw new Error('not a CH8REPLAY file');
  if (Number(m[1]) !== REPLAY_VERSION) throw new Error(`unsupported replay version ${m[1]}`);
  let quirks = m[2];
  if (quirks.startsWith('{')) quirks = JSON.parse(quirks);
  const events = [];
  let prev = -1;
  for (const tok of body.split(/\s+/).filter(Boolean)) {
    const t = /^(\d+):([0-9a-f]{1,4})$/.exec(tok);
    if (!t) throw new Error(`bad event "${tok}"`);
    const frame = Number(t[1]);
    if (frame <= prev) throw new Error(`events out of order at "${tok}"`);
    prev = frame;
    events.push([frame, parseInt(t[2], 16)]);
  }
  return { version: REPLAY_VERSION, quirks, cyclesPerFrame: Number(m[3]), frames: Number(m[4]), events, hash: m[5] === '-' ? null : m[5] };
}

/** Feeds recorded masks into a keypad as frames advance. */
export class InputPlayer {
  constructor(rec) { this.events = rec.events; this.i = 0; }

  frame(n, keypad) {
    while (this.i < this.events.length && this.events[this.i][0] <= n) {
      const mask = this.events[this.i++][1];
      keypad.clear();
      for (let k = 0; k < 16; k++) if (mask & (1 << k)) keypad.press(k);
    }
  }
}

/**
 * Run `rom` for `frames` frames, driving the keypad with `keys` (a function (frame) => mask|undefined
 * or a prebuilt recording). Returns `{ machine, recording }`.
 */
export function recordRun(rom, keyFn, { frames = 60, quirks = 'default', cyclesPerFrame = 12 } = {}) {
  const m = new Machine({ quirks });
  m.loadRom(rom);
  const rec = new InputRecorder({ quirks, cyclesPerFrame });
  for (let f = 0; f < frames; f++) {
    const mask = keyFn(f);
    if (mask !== undefined) { m.keypad.clear(); for (let k = 0; k < 16; k++) if (mask & (1 << k)) m.keypad.press(k); }
    rec.frame(f, m.keypad);
    for (let c = 0; c < cyclesPerFrame; c++) m.step();
    m.advanceTime(TICK_MS);
  }
  return { machine: m, recording: rec.finish(m) };
}

/** Replay a recording on a fresh machine. `verify` reports whether the final hash matches the recorded one. */
export function replay(rom, rec) {
  const m = new Machine({ quirks: rec.quirks });
  m.loadRom(rom);
  const player = new InputPlayer(rec);
  for (let f = 0; f < rec.frames; f++) {
    player.frame(f, m.keypad);
    for (let c = 0; c < rec.cyclesPerFrame; c++) m.step();
    m.advanceTime(TICK_MS);
  }
  const hash = stateHash(m);
  return { machine: m, hash, verified: rec.hash === null ? null : rec.hash === hash };
}
