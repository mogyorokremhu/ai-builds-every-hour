// Load/add opcodes: 6xkk, 7xkk, Annn, Bnnn.
export const loadOps = {
  /** 6xkk: Vx = kk. */
  LD_BYTE(m, d) {
    m.cpu.setV(d.x, d.kk);
  },
  /** 7xkk: Vx += kk (wraps, VF untouched). */
  ADD_BYTE(m, d) {
    m.cpu.setV(d.x, m.cpu.getV(d.x) + d.kk);
  },
  /** Annn: I = nnn. */
  LD_I(m, d) {
    m.cpu.setI(d.nnn);
  },
  /** Bnnn: jump to nnn + V0 (quirk jumpWithVx: Bxnn jumps to xnn + Vx). */
  JP_V0(m, d) {
    m.cpu.setPc(d.nnn + m.cpu.getV(m.quirks.jumpWithVx ? d.x : 0));
  },
};
