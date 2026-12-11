// 4 KB CHIP-8 memory with the built-in hex font and ROM loading.
export const MEMORY_SIZE = 4096;
export const PROGRAM_START = 0x200;
export const FONT_START = 0x050;
export const FONT_HEIGHT = 5;

// 16 glyphs (0-F), 5 bytes each, 4 pixels wide.
export const FONT = Uint8Array.from([
  0xF0, 0x90, 0x90, 0x90, 0xF0, // 0
  0x20, 0x60, 0x20, 0x20, 0x70, // 1
  0xF0, 0x10, 0xF0, 0x80, 0xF0, // 2
  0xF0, 0x10, 0xF0, 0x10, 0xF0, // 3
  0x90, 0x90, 0xF0, 0x10, 0x10, // 4
  0xF0, 0x80, 0xF0, 0x10, 0xF0, // 5
  0xF0, 0x80, 0xF0, 0x90, 0xF0, // 6
  0xF0, 0x10, 0x20, 0x40, 0x40, // 7
  0xF0, 0x90, 0xF0, 0x90, 0xF0, // 8
  0xF0, 0x90, 0xF0, 0x10, 0xF0, // 9
  0xF0, 0x90, 0xF0, 0x90, 0x90, // A
  0xE0, 0x90, 0xE0, 0x90, 0xE0, // B
  0xF0, 0x80, 0x80, 0x80, 0xF0, // C
  0xE0, 0x90, 0x90, 0x90, 0xE0, // D
  0xF0, 0x80, 0xF0, 0x80, 0xF0, // E
  0xF0, 0x80, 0xF0, 0x80, 0x80, // F
]);

export class Memory {
  constructor() {
    this.bytes = new Uint8Array(MEMORY_SIZE);
    this.reset();
  }

  /** Zero everything and reinstall the font. */
  reset() {
    this.bytes.fill(0);
    this.bytes.set(FONT, FONT_START);
  }

  #check(addr) {
    if (!Number.isInteger(addr) || addr < 0 || addr >= MEMORY_SIZE) {
      throw new RangeError(`address out of range: ${addr}`);
    }
  }

  read(addr) {
    this.#check(addr);
    return this.bytes[addr];
  }

  write(addr, value) {
    this.#check(addr);
    this.bytes[addr] = value & 0xff;
  }

  /** Big-endian 16-bit read (an opcode). */
  readWord(addr) {
    return (this.read(addr) << 8) | this.read(addr + 1);
  }

  /** Address of the glyph for hex digit 0-F. */
  static glyphAddress(digit) {
    return FONT_START + (digit & 0xf) * FONT_HEIGHT;
  }

  /** Copy a ROM (Uint8Array or array) into memory at 0x200; returns its length. */
  loadRom(rom, start = PROGRAM_START) {
    const data = rom instanceof Uint8Array ? rom : Uint8Array.from(rom);
    if (start + data.length > MEMORY_SIZE) {
      throw new RangeError(`ROM of ${data.length} bytes does not fit at 0x${start.toString(16)}`);
    }
    this.bytes.set(data, start);
    return data.length;
  }
}
