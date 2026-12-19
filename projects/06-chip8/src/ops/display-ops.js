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
  /** 00Cn: scroll the display down n rows (SUPER-CHIP). */
  SCD(m, d) {
    m.display.scrollDown(d.n);
  },
  /** 00FB: scroll the display right 4 pixels (SUPER-CHIP). */
  SCR(m) {
    m.display.scrollRight(4);
  },
  /** 00FC: scroll the display left 4 pixels (SUPER-CHIP). */
  SCL(m) {
    m.display.scrollLeft(4);
  },
  /** 00FD: stop the interpreter (SUPER-CHIP). The machine stays halted until reset. */
  EXIT(m) {
    m.halted = true;
    m.cpu.setPc(m.cpu.pc - 2); // keep PC on the EXIT so a debugger shows where it stopped
  },
  /** Dxyn: draw n-byte sprite from memory[I] at (Vx, Vy); VF = collision. Dxy0 in hi-res draws 16x16. */
  DRW(m, d) {
    if (m.quirks.displayWait) {
      if (!m.vblank) { m.cpu.setPc(m.cpu.pc - 2); return; } // stall: retry this Dxyn next cycle
      m.vblank = false;
    }
    const planes = m.display.selected();
    const vx = m.cpu.getV(d.x), vy = m.cpu.getV(d.y);
    let collision = 0, addr = m.cpu.I;
    const big = d.n === 0 && m.display.hires; // SUPER-CHIP: Dxy0 in hi-res draws a 16x16 sprite (32 bytes)
    for (const p of planes) { // XO-CHIP: with two planes selected, plane 0 data comes first, then plane 1 data
      const rows = [];
      if (big) {
        for (let r = 0; r < 16; r++) rows.push((m.memory.read(addr + 2 * r) << 8) | m.memory.read(addr + 2 * r + 1));
        addr += 32;
      } else {
        for (let r = 0; r < d.n; r++) rows.push(m.memory.read(addr + r));
        addr += d.n;
      }
      collision |= m.display.drawSprite(vx, vy, rows, big ? 16 : 8, p);
    }
    m.cpu.setV(0xf, collision);
  },
  /** Fn01: select the drawing bitplanes (XO-CHIP). n = 0 none, 1 plane 0, 2 plane 1, 3 both. */
  PLANE(m, d) {
    m.display.setPlane(d.x);
  },
  /** Fx29: point I at the built-in glyph for the low nibble of Vx. */
  LD_FONT(m, d) {
    m.cpu.setI(Memory.glyphAddress(m.cpu.getV(d.x)));
  },
  /** Fx30: point I at the 8x10 big glyph for Vx (SUPER-CHIP, decimal digits 0-9). */
  LD_BIGFONT(m, d) {
    m.cpu.setI(Memory.bigGlyphAddress(m.cpu.getV(d.x)));
  },
};
