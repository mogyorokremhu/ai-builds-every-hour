// A scripted end-to-end walkthrough of the toolchain: assemble -> disassemble -> run -> record -> replay -> save/load.
// `runExampleSession()` returns the transcript lines and a result object so tests can check every step.
import { assembleToBytes } from './asm/index.js';
import { disassemble, formatDisasm } from './disasm.js';
import { Machine } from './machine.js';
import { TICK_MS } from './timers.js';
import { renderHalfBlock } from './ascii.js';
import { recordRun, replay, serializeReplay, parseReplay, stateHash } from './input-replay.js';
import { saveState, loadState } from './savestate.js';

/** A tiny "keypad painter": key 5 moves a dot right, key 7 moves it left; the dot is XOR-drawn each frame. */
export const SESSION_SOURCE = `
; example session ROM — move a 2x2 dot with keys 7 (left) and 5 (right)
  ld v0, 30
  ld v1, 14
loop:
  ld i, dot
  drw v0, v1, 2        ; erase
  ld v2, 7
  sknp v2
  add v0, 0xFF         ; left
  ld v2, 5
  sknp v2
  add v0, 1            ; right
  ld i, dot
  drw v0, v1, 2        ; draw
  jp loop
dot:
  db 0xC0, 0xC0
`;

/** Key schedule used by the session: hold 5 for frames 5-24, then 7 for frames 30-39. */
export const SESSION_KEYS = (f) => (f >= 5 && f < 25 ? 1 << 5 : f >= 30 && f < 40 ? 1 << 7 : f === 25 || f === 40 ? 0 : undefined);

export function runExampleSession({ frames = 60 } = {}) {
  const out = [];
  const say = (s = '') => out.push(s);
  say('== 1. assemble ==');
  const rom = assembleToBytes(SESSION_SOURCE);
  say(`assembled ${rom.length} bytes`);
  say('== 2. disassemble ==');
  say(formatDisasm(disassemble(rom).slice(0, 6)));
  say('== 3. run with scripted keys and record ==');
  const run = recordRun(rom, SESSION_KEYS, { frames });
  const hash = stateHash(run.machine);
  say(`ran ${frames} frames (${Math.round(frames * TICK_MS)} ms of emulated time), V0=${run.machine.cpu.V[0]}, hash ${hash}`);
  say('== 4. replay the recording ==');
  const text = serializeReplay(run.recording);
  const rec = parseReplay(text);
  const again = replay(rom, rec);
  say(`recording is ${text.length} chars; replay ${again.verified ? 'verified' : 'MISMATCHED'}`);
  say('== 5. save state, reload into a fresh machine ==');
  const snap = JSON.parse(JSON.stringify(saveState(run.machine)));
  const fresh = new Machine({ quirks: rec.quirks });
  loadState(fresh, snap);
  const restored = stateHash(fresh) === hash;
  say(`restored machine ${restored ? 'matches' : 'differs from'} the original`);
  say('== 6. final screen ==');
  say(renderHalfBlock(run.machine.display));
  return { lines: out, rom, hash, verified: again.verified, restored, v0: run.machine.cpu.V[0] };
}
