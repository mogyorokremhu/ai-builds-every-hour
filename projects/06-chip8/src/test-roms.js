// Known opcode test ROMs: tiny hand-assembled programs with the register/memory state they must leave behind.
import { runRom } from './rom-runner.js';

const START = 0x200;

/** Turn 16-bit words into bytes and append a jump-to-self so runRom() reports 'halt'. */
function prog(words) {
  const all = [...words, 0x1000 | (START + 2 * words.length)];
  return Uint8Array.from(all.flatMap((w) => [w >> 8, w & 0xff]));
}

const FILLER = [0x1206, 0x1208, 0x120a, 0x120c, 0x120e, 0x1210]; // self-jumps at 0x206..0x210

/**
 * Each entry: { name, rom, quirks, expect: { v?: {index: value}, i?: number, mem?: {addr: value} } }.
 * Entries with the same program but different quirks show exactly where interpreters disagree.
 */
export const TEST_ROMS = [
  {
    name: 'add-carry',
    rom: prog([0x60ff, 0x6101, 0x8014]), // V0=255, V1=1, V0+=V1
    quirks: 'default',
    expect: { v: { 0: 0x00, 1: 0x01, 0xf: 1 } },
  },
  {
    name: 'sub-no-borrow',
    rom: prog([0x6005, 0x6103, 0x8015]), // V0 = 5 - 3
    quirks: 'default',
    expect: { v: { 0: 2, 0xf: 1 } },
  },
  {
    name: 'sub-borrow',
    rom: prog([0x6003, 0x6105, 0x8015]), // V0 = 3 - 5 wraps, VF = 0
    quirks: 'default',
    expect: { v: { 0: 0xfe, 0xf: 0 } },
  },
  {
    name: 'bcd',
    rom: prog([0x60ea, 0xa300, 0xf033]), // 234 -> I[0..2]
    quirks: 'default',
    expect: { mem: { 0x300: 2, 0x301: 3, 0x302: 4 }, i: 0x300 },
  },
  {
    name: 'call-return',
    rom: prog([0x2206, 0x6101, 0x120a, 0x6007, 0x00ee]), // call sub at 0x206 (V0=7, return); then V1=1
    quirks: 'default',
    expect: { v: { 0: 7, 1: 1 } },
  },
  {
    name: 'font-digit',
    rom: prog([0x600a, 0xf029]), // I = glyph for 0xA
    quirks: 'default',
    expect: { i: 0x50 + 5 * 0xa },
  },
  // Shift quirk: 8xy6 with V0=0x81, V1=0x06
  {
    name: 'shift-cosmac',
    rom: prog([0x6081, 0x6106, 0x8016]),
    quirks: 'cosmac', // shifts Vy: V0 = 6 >> 1
    expect: { v: { 0: 3, 0xf: 0 } },
  },
  {
    name: 'shift-superchip',
    rom: prog([0x6081, 0x6106, 0x8016]),
    quirks: 'superchip', // shifts Vx in place: 0x81 >> 1, VF = 1
    expect: { v: { 0: 0x40, 0xf: 1 } },
  },
  // Load/store quirk: Fx55 with I=0x300, x=2
  {
    name: 'store-cosmac',
    rom: prog([0xa300, 0xf255]),
    quirks: 'cosmac',
    expect: { i: 0x303 },
  },
  {
    name: 'store-modern',
    rom: prog([0xa300, 0xf255]),
    quirks: 'modern',
    expect: { i: 0x300 },
  },
  // Jump quirk: Bnnn (nnn=0x20c) lands on 0x20c + V0 (cosmac) or 0x20c + V2 (superchip); every landing spot is a self-jump.
  {
    name: 'jump-v0',
    rom: prog([0x6002, 0x6204, 0xb20c, ...FILLER]),
    quirks: 'cosmac',
    expect: { pc: 0x20e },
  },
  {
    name: 'jump-vx',
    rom: prog([0x6002, 0x6204, 0xb20c, ...FILLER]),
    quirks: 'superchip',
    expect: { pc: 0x210 },
  },
];

/**
 * Run one test ROM and compare against its expectations.
 * @returns {{name: string, ok: boolean, problems: string[], result: object}}
 */
export function checkTestRom(entry, opts = {}) {
  const result = runRom(entry.rom, { quirks: entry.quirks, maxCycles: 2000, ...opts });
  const m = result.machine;
  const problems = [];
  if (result.reason === 'error') problems.push(`error: ${result.error?.message}`);
  const { v = {}, mem = {}, i, pc } = entry.expect;
  for (const [r, want] of Object.entries(v)) {
    const got = m.cpu.getV(Number(r));
    if (got !== want) problems.push(`V${Number(r).toString(16).toUpperCase()}: want ${want}, got ${got}`);
  }
  for (const [a, want] of Object.entries(mem)) {
    const got = m.memory.read(Number(a));
    if (got !== want) problems.push(`mem[${Number(a).toString(16)}]: want ${want}, got ${got}`);
  }
  if (i !== undefined && m.cpu.I !== i) problems.push(`I: want ${i}, got ${m.cpu.I}`);
  if (pc !== undefined && m.cpu.pc !== pc) problems.push(`PC: want ${pc}, got ${m.cpu.pc}`);
  return { name: entry.name, ok: problems.length === 0, problems, result };
}

/** Run every known ROM; returns the list of results. */
export const checkAll = () => TEST_ROMS.map((e) => checkTestRom(e));
