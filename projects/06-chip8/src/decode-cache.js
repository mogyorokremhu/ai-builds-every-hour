// Basic-block decode cache: decode a straight run of instructions once, then replay it.
// A block starts at some PC and ends at the first instruction that can change control flow (jump,
// call, return, skip, key wait, exit, unknown) or after MAX_BLOCK instructions.
// Safety: every block remembers the raw words it was built from and is re-verified when entered, so
// writes that bypass Memory.write (ROM loads, save-state restore, rewind) can never leave stale code.
// Self-modifying code inside a running block is caught through Memory.writes.
import { decode } from './decoder.js';
import { UnknownOpcodeError } from './machine.js';

export const MAX_BLOCK = 32;

/** Mnemonics after which execution may continue somewhere other than the next word. */
export const BLOCK_ENDERS = new Set([
  'JP', 'JP_V0', 'CALL', 'RET', 'EXIT',
  'SE_BYTE', 'SNE_BYTE', 'SE_REG', 'SNE_REG', 'SKP', 'SKNP', 'LD_KEY',
  'LD_I_LONG', 'SYS', 'UNKNOWN',
]);

export class BlockCache {
  /** @param {import('./machine.js').Machine} machine */
  constructor(machine) {
    this.machine = machine;
    this.blocks = new Map(); // start pc -> { start, words, decoded }
    this.stats = { hits: 0, misses: 0, invalidations: 0, blocksRun: 0, instructions: 0 };
  }

  /** Drop every cached block. */
  clear() {
    this.blocks.clear();
  }

  /** Decode a block starting at `pc` straight from memory; null if even the first word is unreadable. */
  build(pc) {
    const mem = this.machine.memory;
    const words = [];
    const decoded = [];
    for (let at = pc; at + 1 < mem.bytes.length && decoded.length < MAX_BLOCK; at += 2) {
      const op = (mem.bytes[at] << 8) | mem.bytes[at + 1];
      const d = decode(op);
      words.push(op);
      decoded.push(d);
      if (BLOCK_ENDERS.has(d.name)) break;
    }
    return decoded.length ? { start: pc, words, decoded } : null;
  }

  #valid(block) {
    const b = this.machine.memory.bytes;
    for (let i = 0; i < block.words.length; i++) {
      const at = block.start + 2 * i;
      if (((b[at] << 8) | b[at + 1]) !== block.words[i]) return false;
    }
    return true;
  }

  /** The valid block at `pc`, building (or rebuilding) it when needed. */
  lookup(pc) {
    let block = this.blocks.get(pc);
    if (block) {
      if (this.#valid(block)) { this.stats.hits++; return block; }
      this.stats.invalidations++;
      this.blocks.delete(pc);
    }
    block = this.build(pc);
    if (block) { this.stats.misses++; this.blocks.set(pc, block); }
    return block;
  }

  /**
   * Run up to `count` instructions through the cache; same contract as Machine.run
   * (stops on halt or when `until(machine)` is true, returns how many ran).
   */
  run(count, until = null) {
    const m = this.machine;
    let ran = 0;
    while (ran < count) {
      if (m.halted || (until && until(m))) break;
      const block = m.cpu.pc & 1 ? null : this.lookup(m.cpu.pc);
      if (!block) { m.step(); ran++; continue; } // odd or out-of-range PC: let the plain stepper report it
      this.stats.blocksRun++;
      const writes = m.memory.writes;
      for (const d of block.decoded) {
        if (ran >= count || m.halted) break;
        const at = m.cpu.pc;
        const handler = m.handlers[d.name];
        if (!handler) throw new UnknownOpcodeError(d.op, at);
        m.cpu.advance();
        handler(m, d);
        m.cycles++;
        ran++;
        this.stats.instructions++;
        if (m.cpu.pc !== at + 2 || m.memory.writes !== writes) break; // control flow or self-modification
        if (until && until(m)) return ran;
      }
    }
    return ran;
  }

  /** Hit rate 0..1 over lookups so far. */
  get hitRate() {
    const t = this.stats.hits + this.stats.misses + this.stats.invalidations;
    return t ? this.stats.hits / t : 0;
  }
}

/** Convenience: run `count` instructions on `machine` with a fresh cache; returns { ran, cache }. */
export function runCached(machine, count, until = null) {
  const cache = new BlockCache(machine);
  const ran = cache.run(count, until);
  return { ran, cache };
}
