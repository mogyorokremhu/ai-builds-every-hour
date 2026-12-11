// Flow-control opcodes: RET (00EE), JP (1nnn), CALL (2nnn).
export const flowOps = {
  /** 00EE: return from subroutine. */
  RET(m) {
    m.cpu.setPc(m.cpu.pop());
  },
  /** 1nnn: jump to nnn. */
  JP(m, d) {
    m.cpu.setPc(d.nnn);
  },
  /** 2nnn: call subroutine; the return address is the already-advanced PC. */
  CALL(m, d) {
    m.cpu.push(m.cpu.pc);
    m.cpu.setPc(d.nnn);
  },
};
