// Disassembler: turns CHIP-8 words back into assembler-compatible source text.
const h = (n, w = 2) => '0x' + n.toString(16).toUpperCase().padStart(w, '0');
const V = (r) => 'V' + r.toString(16).toUpperCase();

/** Disassemble one 16-bit opcode to text the assembler accepts; unknown words become `dw`. */
export function disasmOp(op, next) {
  op &= 0xffff;
  if (op === 0xf000) return next === undefined ? 'dw 0xF000' : `LDL I, ${h(next & 0xffff, 4)}`;
  const x = (op >> 8) & 0xf, y = (op >> 4) & 0xf, n = op & 0xf, kk = op & 0xff, nnn = op & 0xfff;
  const unk = `dw ${h(op, 4)}`;
  switch (op >> 12) {
    case 0x0:
      if (op === 0x00e0) return 'CLS';
      if (op === 0x00ee) return 'RET';
      if (op === 0x00fe) return 'LOW';
      if (op === 0x00ff) return 'HIGH';
      if (op === 0x00fd) return 'EXIT';
      if (op === 0x00fb) return 'SCR';
      if (op === 0x00fc) return 'SCL';
      if ((op & 0xfff0) === 0x00c0) return `SCD ${n}`;
      return `SYS ${h(nnn, 3)}`;
    case 0x1: return `JP ${h(nnn, 3)}`;
    case 0x2: return `CALL ${h(nnn, 3)}`;
    case 0x3: return `SE ${V(x)}, ${h(kk)}`;
    case 0x4: return `SNE ${V(x)}, ${h(kk)}`;
    case 0x5: return n === 0 ? `SE ${V(x)}, ${V(y)}` : n === 2 ? `SAVE ${V(x)}, ${V(y)}` : n === 3 ? `LOAD ${V(x)}, ${V(y)}` : unk;
    case 0x6: return `LD ${V(x)}, ${h(kk)}`;
    case 0x7: return `ADD ${V(x)}, ${h(kk)}`;
    case 0x8: {
      const names = { 1: 'OR', 2: 'AND', 3: 'XOR', 4: 'ADD', 5: 'SUB', 7: 'SUBN' };
      if (n === 0) return `LD ${V(x)}, ${V(y)}`;
      if (n === 6 || n === 0xe) return `${n === 6 ? 'SHR' : 'SHL'} ${V(x)}, ${V(y)}`;
      return names[n] ? `${names[n]} ${V(x)}, ${V(y)}` : unk;
    }
    case 0x9: return n === 0 ? `SNE ${V(x)}, ${V(y)}` : unk;
    case 0xa: return `LD I, ${h(nnn, 3)}`;
    case 0xb: return `JP V0, ${h(nnn, 3)}`;
    case 0xc: return `RND ${V(x)}, ${h(kk)}`;
    case 0xd: return `DRW ${V(x)}, ${V(y)}, ${n}`;
    case 0xe:
      if (kk === 0x9e) return `SKP ${V(x)}`;
      if (kk === 0xa1) return `SKNP ${V(x)}`;
      return unk;
    case 0xf:
      if (op === 0xf002) return 'AUDIO';
      switch (kk) {
        case 0x3a: return `PITCH ${V(x)}`;
        case 0x01: return `PLANE ${x}`;
        case 0x07: return `LD ${V(x)}, DT`;
        case 0x0a: return `LD ${V(x)}, K`;
        case 0x15: return `LD DT, ${V(x)}`;
        case 0x18: return `LD ST, ${V(x)}`;
        case 0x1e: return `ADD I, ${V(x)}`;
        case 0x29: return `LD F, ${V(x)}`;
        case 0x30: return `LD HF, ${V(x)}`;
        case 0x33: return `LD B, ${V(x)}`;
        case 0x55: return `LD [I], ${V(x)}`;
        case 0x65: return `LD ${V(x)}, [I]`;
        case 0x75: return `LD R, ${V(x)}`;
        case 0x85: return `LD ${V(x)}, R`;
        default: return unk;
      }
    default: return unk;
  }
}

/**
 * Disassemble a byte range. Returns [{addr, op, text, bytes}]. A trailing odd byte becomes `db`.
 * @param {Uint8Array|number[]} bytes
 * @param {{origin?:number}} opts
 */
export function disassemble(bytes, { origin = 0x200 } = {}) {
  const out = [];
  for (let i = 0; i < bytes.length; i += 2) {
    const addr = origin + i;
    if (i + 1 >= bytes.length) {
      out.push({ addr, op: bytes[i], text: `db ${h(bytes[i])}`, bytes: [bytes[i]] });
      break;
    }
    const op = (bytes[i] << 8) | bytes[i + 1];
    if (op === 0xf000 && i + 3 < bytes.length) {
      const arg = (bytes[i + 2] << 8) | bytes[i + 3];
      out.push({ addr, op, text: disasmOp(op, arg), bytes: [bytes[i], bytes[i + 1], bytes[i + 2], bytes[i + 3]] });
      i += 2;
      continue;
    }
    out.push({ addr, op, text: disasmOp(op), bytes: [bytes[i], bytes[i + 1]] });
  }
  return out;
}

/** Listing text: `0200  6005  LD V0, 0x05`. */
export function formatDisasm(lines) {
  return lines.map((l) => {
    const b = l.bytes.map((v) => v.toString(16).padStart(2, '0')).join('');
    return `${l.addr.toString(16).padStart(4, '0')}  ${b.padEnd(4)}  ${l.text}`;
  }).join('\n');
}
