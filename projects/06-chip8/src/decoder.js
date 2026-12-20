// Opcode decoder: splits a 16-bit word into its fields and names the instruction.
export function decode(op) {
  op &= 0xffff;
  return {
    op,
    nibble: op >> 12,
    x: (op >> 8) & 0xf,
    y: (op >> 4) & 0xf,
    n: op & 0xf,
    kk: op & 0xff,
    nnn: op & 0xfff,
    name: mnemonic(op),
  };
}

/** Identify the instruction by name, or 'UNKNOWN'. */
export function mnemonic(op) {
  const hi = op >> 12;
  const n = op & 0xf;
  const kk = op & 0xff;
  switch (hi) {
    case 0x0:
      if (op === 0x00e0) return 'CLS';
      if (op === 0x00ee) return 'RET';
      if (op === 0x00fe) return 'LOW';
      if (op === 0x00ff) return 'HIGH';
      if (op === 0x00fd) return 'EXIT';
      if (op === 0x00fb) return 'SCR';
      if (op === 0x00fc) return 'SCL';
      if ((op & 0xfff0) === 0x00c0) return 'SCD';
      return 'SYS';
    case 0x1: return 'JP';
    case 0x2: return 'CALL';
    case 0x3: return 'SE_BYTE';
    case 0x4: return 'SNE_BYTE';
    case 0x5: return n === 0 ? 'SE_REG' : n === 2 ? 'LD_RANGE_STORE' : n === 3 ? 'LD_RANGE_LOAD' : 'UNKNOWN';
    case 0x6: return 'LD_BYTE';
    case 0x7: return 'ADD_BYTE';
    case 0x8: {
      const names = { 0: 'LD_REG', 1: 'OR', 2: 'AND', 3: 'XOR', 4: 'ADD_REG', 5: 'SUB', 6: 'SHR', 7: 'SUBN', 0xe: 'SHL' };
      return names[n] ?? 'UNKNOWN';
    }
    case 0x9: return n === 0 ? 'SNE_REG' : 'UNKNOWN';
    case 0xa: return 'LD_I';
    case 0xb: return 'JP_V0';
    case 0xc: return 'RND';
    case 0xd: return 'DRW';
    case 0xe: return kk === 0x9e ? 'SKP' : kk === 0xa1 ? 'SKNP' : 'UNKNOWN';
    case 0xf: {
      if (op === 0xf000) return 'LD_I_LONG';
      if (op === 0xf002) return 'AUDIO_PATTERN';
      const names = { 0x01: 'PLANE', 0x07: 'LD_VX_DT', 0x0a: 'LD_KEY', 0x15: 'LD_DT', 0x18: 'LD_ST', 0x1e: 'ADD_I', 0x29: 'LD_FONT', 0x30: 'LD_BIGFONT', 0x33: 'LD_BCD', 0x3a: 'PITCH', 0x75: 'LD_FLAGS_STORE', 0x85: 'LD_FLAGS_LOAD', 0x55: 'LD_MEM_STORE', 0x65: 'LD_MEM_LOAD' };
      return names[kk] ?? 'UNKNOWN';
    }
    default: return 'UNKNOWN';
  }
}
