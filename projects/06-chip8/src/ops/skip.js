// Conditional-skip opcodes: 3xkk, 4xkk, 5xy0, 9xy0.
// A skip jumps over the whole next instruction: XO-CHIP's F000 NNNN is 4 bytes long.
const skipIf = (m, cond) => {
  if (!cond) return;
  const long = m.memory.readWord(m.cpu.pc) === 0xf000;
  m.cpu.advance(long ? 2 : 1);
};

export const skipOps = {
  /** 3xkk: skip next instruction if Vx == kk. */
  SE_BYTE: (m, d) => skipIf(m, m.cpu.getV(d.x) === d.kk),
  /** 4xkk: skip next instruction if Vx != kk. */
  SNE_BYTE: (m, d) => skipIf(m, m.cpu.getV(d.x) !== d.kk),
  /** 5xy0: skip next instruction if Vx == Vy. */
  SE_REG: (m, d) => skipIf(m, m.cpu.getV(d.x) === m.cpu.getV(d.y)),
  /** 9xy0: skip next instruction if Vx != Vy. */
  SNE_REG: (m, d) => skipIf(m, m.cpu.getV(d.x) !== m.cpu.getV(d.y)),
};
