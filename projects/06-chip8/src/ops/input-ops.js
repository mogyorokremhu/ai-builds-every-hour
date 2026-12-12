// Key-skip opcodes: Ex9E (SKP) and ExA1 (SKNP). Uses the low nibble of Vx as the key.
export const inputOps = {
  /** Ex9E: skip next instruction if key Vx is pressed. */
  SKP: (m, d) => {
    if (m.keypad.isDown(m.cpu.getV(d.x) & 0xf)) m.cpu.advance();
  },
  /** ExA1: skip next instruction if key Vx is not pressed. */
  SKNP: (m, d) => {
    if (!m.keypad.isDown(m.cpu.getV(d.x) & 0xf)) m.cpu.advance();
  },
};
