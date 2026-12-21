// Headless CLI runner: run a ROM (built-in name, .ch8 binary or .asm source) without any UI.
// Pure core (`parseArgs`, `runHeadless`) so it can be tested; scripts/headless.js is the thin process wrapper.
import { readFileSync, writeFileSync } from 'node:fs';
import { assembleToBytes } from './asm/index.js';
import { builtinRom, builtinNames, validateRom } from './rom-loader.js';
import { Machine } from './machine.js';
import { TICK_MS } from './timers.js';
import { renderAscii, renderHalfBlock } from './ascii.js';
import { stateHash, recordRun, replay, serializeReplay, parseReplay } from './input-replay.js';
import { stringifyState } from './savestate.js';

export const USAGE = `Usage: node scripts/headless.js <rom> [options]
  <rom>            built-in name (e.g. "pong"), a .ch8 binary or a .asm source file
  --frames N       frames to run (default 60)
  --cpf N          CPU cycles per frame (default 12)
  --quirks NAME    quirk preset (default "default")
  --keys SPEC      scripted keys, "frame:key[+key],..." e.g. "3:5,10:5+2,20:-" ("-" releases all)
  --screen STYLE   print the final screen: block | hash | half
  --hash           print the final state hash
  --json           print a JSON summary instead of text
  --save FILE      write the final machine state as JSON
  --record FILE    write an input recording (CH8REPLAY) of the run
  --replay FILE    replay a recording and verify its hash (frames/quirks come from the file)
  --list           list built-in ROM names
  --help           show this text`;

const VALUE_FLAGS = new Set(['frames', 'cpf', 'quirks', 'keys', 'screen', 'save', 'record', 'replay']);
const BOOL_FLAGS = new Set(['hash', 'json', 'list', 'help']);

/** Parse argv (without node/script) into `{ rom, opts }`; throws Error with a readable message on bad input. */
export function parseArgs(argv) {
  const opts = { frames: 60, cpf: 12, quirks: 'default' };
  let rom = null;
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith('--')) {
      const name = a.slice(2);
      if (BOOL_FLAGS.has(name)) opts[name] = true;
      else if (VALUE_FLAGS.has(name)) {
        if (i + 1 >= argv.length) throw new Error(`option --${name} needs a value`);
        opts[name] = argv[++i];
      } else throw new Error(`unknown option --${name}`);
    } else if (rom === null) rom = a;
    else throw new Error(`unexpected argument "${a}"`);
  }
  for (const k of ['frames', 'cpf']) {
    opts[k] = Number(opts[k]);
    if (!Number.isInteger(opts[k]) || opts[k] < 1) throw new Error(`--${k} must be a positive integer`);
  }
  if (opts.screen && !['block', 'hash', 'half'].includes(opts.screen)) throw new Error('--screen must be block, hash or half');
  return { rom, opts };
}

/** Parse "3:5,10:5+2,20:-" into a sorted list of [frame, mask]. */
export function parseKeySpec(spec) {
  const out = [];
  for (const part of spec.split(',').map((s) => s.trim()).filter(Boolean)) {
    const m = /^(\d+):(-|[0-9a-fA-F](?:\+[0-9a-fA-F])*)$/.exec(part);
    if (!m) throw new Error(`bad key spec "${part}" (expected frame:key[+key] or frame:-)`);
    let mask = 0;
    if (m[2] !== '-') for (const k of m[2].split('+')) mask |= 1 << parseInt(k, 16);
    out.push([Number(m[1]), mask]);
  }
  return out.sort((a, b) => a[0] - b[0]);
}

/** Turn a key schedule into the `(frame) => mask|undefined` function recordRun expects. */
export function keyScheduleFn(schedule) {
  const byFrame = new Map(schedule);
  return (f) => byFrame.get(f);
}

/** Load ROM bytes from a built-in name, `.asm` source or raw binary. `readFile` is injectable for tests. */
export function loadRomArg(arg, readFile = (p) => readFileSync(p)) {
  if (builtinNames().includes(arg)) return builtinRom(arg).bytes;
  const data = readFile(arg);
  if (/\.(asm|s|8o)$/i.test(arg)) return validateRom(assembleToBytes(Buffer.from(data).toString('utf8'), { file: arg }));
  return validateRom(new Uint8Array(data));
}

/**
 * Execute the CLI. `io` supplies `readFile(path)`, `writeFile(path, text)`.
 * Returns `{ code, stdout, stderr }` instead of touching the process.
 */
export function runHeadless(argv, io = {}) {
  const readFile = io.readFile ?? ((p) => readFileSync(p));
  const writeFile = io.writeFile ?? ((p, t) => writeFileSync(p, t));
  let parsed;
  try { parsed = parseArgs(argv); } catch (e) { return { code: 2, stdout: '', stderr: `${e.message}\n${USAGE}\n` }; }
  const { rom, opts } = parsed;
  if (opts.help) return { code: 0, stdout: `${USAGE}\n`, stderr: '' };
  if (opts.list) return { code: 0, stdout: `${builtinNames().join('\n')}\n`, stderr: '' };
  if (!rom) return { code: 2, stdout: '', stderr: `missing <rom>\n${USAGE}\n` };

  try {
    const bytes = loadRomArg(rom, readFile);
    let machine; let recording = null; let verified = null; let frames = opts.frames; let quirks = opts.quirks;
    if (opts.replay) {
      recording = parseReplay(Buffer.from(readFile(opts.replay)).toString('utf8'));
      const out = replay(bytes, recording);
      machine = out.machine; verified = out.verified; frames = recording.frames; quirks = recording.quirks;
    } else {
      const schedule = opts.keys ? parseKeySpec(opts.keys) : [];
      const out = recordRun(bytes, keyScheduleFn(schedule), { frames, quirks, cyclesPerFrame: opts.cpf });
      machine = out.machine; recording = out.recording;
    }
    const hash = stateHash(machine);
    const summary = { rom, frames, quirks, cycles: machine.cycles, pc: machine.cpu.pc, hash, ticksMs: Math.round(frames * TICK_MS) };
    if (verified !== null) summary.verified = verified;
    if (opts.save) writeFile(opts.save, stringifyState(machine));
    if (opts.record && !opts.replay) writeFile(opts.record, serializeReplay(recording));
    const lines = [];
    if (opts.json) lines.push(JSON.stringify(summary));
    else {
      lines.push(`${rom}: ${frames} frames, ${summary.cycles} cycles, pc=0x${summary.pc.toString(16).padStart(3, '0')}`);
      if (opts.hash || verified !== null) lines.push(`hash ${hash}${verified === null ? '' : verified ? ' (replay verified)' : ' (REPLAY MISMATCH)'}`);
    }
    if (opts.screen) lines.push(opts.screen === 'half' ? renderHalfBlock(machine.display) : renderAscii(machine.display, { style: opts.screen }));
    return { code: verified === false ? 1 : 0, stdout: `${lines.join('\n')}\n`, stderr: '' };
  } catch (e) {
    return { code: 1, stdout: '', stderr: `error: ${e.message}\n` };
  }
}
