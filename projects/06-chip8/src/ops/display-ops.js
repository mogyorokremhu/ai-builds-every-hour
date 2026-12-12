// Display opcodes: 00E0 (clear) and Dxyn (draw sprite, VF = collision).
export const displayOps = {
  /** 00E0: clear the screen. */
  CLS(m) {
    m.display.clear();
  },
  /** Dxyn: draw n-byte sprite from memory[I] at (Vx, Vy); VF = collision. */
  DRW(m, d) {
    const rows = [];
    for (let r = 0; r < d.n; r++) rows.push(m.memory.read(m.cpu.I + r));
    m.cpu.setV(0xf, m.display.drawSprite(m.cpu.getV(d.x), m.cpu.getV(d.y), rows));
  },
};
