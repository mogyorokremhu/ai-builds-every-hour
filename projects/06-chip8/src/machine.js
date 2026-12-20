// The machine: memory + CPU state + a fetch/decode/execute loop driven by a handler table.
import { Memory } from './memory.js';
import { CpuState } from './cpu-state.js';
import { decode } from './decoder.js';
import { flowOps } from './ops/flow.js';
import { skipOps } from './ops/skip.js';
import { loadOps } from './ops/load.js';
import { aluOps } from './ops/alu.js';
import { randomOps, seededRng } from './ops/random.js';
import { memoryOps } from './ops/memory-ops.js';
import { Display } from './display.js';
import { displayOps } from './ops/display-ops.js';
import { Keypad } from './keypad.js';
import { inputOps } from './ops/input-ops.js';
import { Timers } from './timers.js';
import { timerOps } from './ops/timer-ops.js';
import { flagOps } from './ops/flag-ops.js';
import { rangeOps } from './ops/range-ops.js';
import { audioOps } from './ops/audio-ops.js';
import { AudioPattern } from './audio-pattern.js';
import { longLoadOps } from './ops/long-load.js';
import { SilentBeeper } from './beeper.js';
import { makeQuirks } from './quirks.js';

export class UnknownOpcodeError extends Error {
  constructor(op, pc) {
    super(`unknown opcode 0x${op.toString(16).padStart(4, '0')} at 0x${pc.toString(16).padStart(3, '0')}`);
    this.name = 'UnknownOpcodeError';
    this.op = op;
    this.pc = pc;
  }
}

export class Machine {
  /** @param {{ops?: Array<Record<string, Function>>, rng?: () => number, beeper?: object, quirks?: string|object}} [options] extra handler tables merged over the defaults */
  constructor({ ops = [], rng = seededRng(0xc8), beeper = new SilentBeeper(), quirks = 'default' } = {}) {
    this.quirks = makeQuirks(quirks);
    this.beeper = beeper;
    this.rng = rng; // () => byte 0..255
    this.memory = new Memory();
    this.cpu = new CpuState();
    this.display = new Display({ wrap: this.quirks.wrapSprites });
    this.keypad = new Keypad();
    this.timers = new Timers();
    this.audio = new AudioPattern();
    this.flags = new Uint8Array(16); // SUPER-CHIP persistent flag registers; survive reset()
    this.waitingForKey = false;
    this.vblank = false; // set by advanceTime on each 60 Hz tick; consumed by Dxyn under displayWait
    this.cycles = 0;
    this.halted = false; // set by 00FD (EXIT); step() does nothing while halted
    this.handlers = {};
    for (const table of [flowOps, skipOps, loadOps, aluOps, randomOps, memoryOps, displayOps, inputOps, timerOps, flagOps, rangeOps, longLoadOps, audioOps, ...ops]) this.install(table);
  }

  /** Register handlers keyed by mnemonic (see decoder.js); each is (machine, decoded) => void. */
  install(table) {
    Object.assign(this.handlers, table);
  }

  /** Switch quirk set at runtime (preset name or overrides object); sprite wrapping follows. */
  setQuirks(spec, overrides) {
    this.quirks = makeQuirks(spec, overrides);
    this.display.wrap = this.quirks.wrapSprites;
  }

  reset() {
    this.memory.reset();
    this.cpu.reset();
    if (this.display.hires) this.display.setHires(false);
    this.display.clear();
    this.keypad.clear();
    this.timers.reset();
    this.audio.reset();
    this.beeper.stop();
    this.waitingForKey = false;
    this.vblank = false;
    this.halted = false;
    this.cycles = 0;
  }

  loadRom(rom) {
    return this.memory.loadRom(rom);
  }

  /** Read the opcode at PC and move PC past it. Returns the raw word. */
  fetch() {
    const op = this.memory.readWord(this.cpu.pc);
    this.cpu.advance();
    return op;
  }

  /** Run one instruction. Returns the decoded instruction that was executed. */
  step() {
    if (this.halted) return decode(this.memory.readWord(this.cpu.pc));
    const at = this.cpu.pc;
    const op = this.fetch();
    const d = decode(op);
    const handler = this.handlers[d.name];
    if (!handler) {
      this.cpu.setPc(at);
      throw new UnknownOpcodeError(op, at);
    }
    handler(this, d);
    this.cycles++;
    return d;
  }

  /** Advance the 60 Hz timers by `ms` of wall-clock time and sync the beeper. Returns ticks run. */
  advanceTime(ms) {
    const ticks = this.timers.advance(ms);
    if (ticks > 0) this.vblank = true;
    this.beeper.set(this.timers.beeping);
    return ticks;
  }

  /** Run up to `count` instructions; stops early (returning how many ran) when `until(machine)` is true. */
  run(count, until = null) {
    let ran = 0;
    while (ran < count) {
      if (this.halted || (until && until(this))) break;
      this.step();
      ran++;
    }
    return ran;
  }
}
