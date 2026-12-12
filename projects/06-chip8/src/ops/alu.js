// ALU opcodes 8xy0-8xyE. VF is written AFTER the result so that Vx == VF still ends with the flag.
const flag = (m, v) => m.cpu.setV(0xf, v ? 1 : 0);

export const aluOps = {
  /** 8xy0: Vx = Vy. */
  LD_REG(m, d) {
    m.cpu.setV(d.x, m.cpu.getV(d.y));
  },
  /** 8xy1: Vx |= Vy. */
  OR(m, d) {
    m.cpu.setV(d.x, m.cpu.getV(d.x) | m.cpu.getV(d.y));
  },
  /** 8xy2: Vx &= Vy. */
  AND(m, d) {
    m.cpu.setV(d.x, m.cpu.getV(d.x) & m.cpu.getV(d.y));
  },
  /** 8xy3: Vx ^= Vy. */
  XOR(m, d) {
    m.cpu.setV(d.x, m.cpu.getV(d.x) ^ m.cpu.getV(d.y));
  },
  /** 8xy4: Vx += Vy, VF = carry. */
  ADD_REG(m, d) {
    const sum = m.cpu.getV(d.x) + m.cpu.getV(d.y);
    m.cpu.setV(d.x, sum & 0xff);
    flag(m, sum > 0xff);
  },
  /** 8xy5: Vx -= Vy, VF = NOT borrow. */
  SUB(m, d) {
    const a = m.cpu.getV(d.x), b = m.cpu.getV(d.y);
    m.cpu.setV(d.x, (a - b) & 0xff);
    flag(m, a >= b);
  },
  /** 8xy6: Vx = Vy >> 1 (quirk shiftUsesVy off: Vx >> 1), VF = shifted-out bit. */
  SHR(m, d) {
    const src = m.cpu.getV(m.quirks.shiftUsesVy ? d.y : d.x);
    m.cpu.setV(d.x, src >> 1);
    flag(m, src & 1);
  },
  /** 8xy7: Vx = Vy - Vx, VF = NOT borrow. */
  SUBN(m, d) {
    const a = m.cpu.getV(d.x), b = m.cpu.getV(d.y);
    m.cpu.setV(d.x, (b - a) & 0xff);
    flag(m, b >= a);
  },
  /** 8xyE: Vx = Vy << 1 (quirk shiftUsesVy off: Vx << 1), VF = shifted-out bit. */
  SHL(m, d) {
    const src = m.cpu.getV(m.quirks.shiftUsesVy ? d.y : d.x);
    m.cpu.setV(d.x, (src << 1) & 0xff);
    flag(m, src & 0x80);
  },
};
