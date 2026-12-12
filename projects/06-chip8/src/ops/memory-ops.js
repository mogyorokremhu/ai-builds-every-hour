// Memory opcodes: Fx1E, Fx33, Fx55, Fx65. (Load/store leave I unchanged unless quirk loadStoreIncrementsI advances it.)
export const memoryOps = {
  /** Fx1E: I += Vx (12-bit wrap, VF untouched). */
  ADD_I(m, d) {
    m.cpu.setI(m.cpu.I + m.cpu.getV(d.x));
  },
  /** Fx33: store BCD of Vx at I (hundreds), I+1 (tens), I+2 (ones). */
  LD_BCD(m, d) {
    const v = m.cpu.getV(d.x);
    const i = m.cpu.I;
    m.memory.write(i, Math.floor(v / 100));
    m.memory.write(i + 1, Math.floor(v / 10) % 10);
    m.memory.write(i + 2, v % 10);
  },
  /** Fx55: store V0..Vx into memory starting at I. */
  LD_MEM_STORE(m, d) {
    for (let r = 0; r <= d.x; r++) m.memory.write(m.cpu.I + r, m.cpu.getV(r));
    if (m.quirks.loadStoreIncrementsI) m.cpu.setI(m.cpu.I + d.x + 1);
  },
  /** Fx65: read V0..Vx from memory starting at I. */
  LD_MEM_LOAD(m, d) {
    for (let r = 0; r <= d.x; r++) m.cpu.setV(r, m.memory.read(m.cpu.I + r));
    if (m.quirks.loadStoreIncrementsI) m.cpu.setI(m.cpu.I + d.x + 1);
  },
};
