// Display opcodes: 00E0 (clear), Dxyn (draw sprite, VF = collision) and Fx29 (font glyph address).
import { Memory } from '../memory.js';

export const displayOps = {
  /** 00E0: clear the screen. */
  CLS(m) {
    m.display.clear();
  },
  /** 00FF: enable the 128x64 SUPER-CHIP high-resolution mode (clears the screen). */
  HIGH(m) {
    m.display.setHires(true);
  },
  /** 00FE: return to the 64x32 low-resolution mode (clears the screen). */
  LOW(m) {
    m.display.setHires(false);
  },
  /** Dxyn: draw n-byte sprite from memory[I] at (Vx, Vy); VF = collision. */
  DRW(m, d) {
    if (m.quirks.displayWait) {
      if (!m.vblank) { m.cpu.setPc(m.cpu.pc - 2); return; } // stall: retry this Dxyn next cycle
      m.vblank = false;
    }
    const rows = [];
    for (let r = 0; r < d.n; r++) rows.push(m.memory.read(m.cpu.I + r));
    m.cpu.setV(0xf, m.display.drawSprite(m.cpu.getV(d.x), m.cpu.getV(d.y), rows));
  },
  /** Fx29: point I at the built-in glyph for the low nibble of Vx. */
  LD_FONT(m, d) {
    m.cpu.setI(Memory.glyphAddress(m.cpu.getV(d.x)));
  },
};
