// XO-CHIP F000 NNNN: a 4-byte instruction that loads a full 16-bit value into I.
// The second word is read from the program stream and PC moves past it.
export const longLoadOps = {
  LD_I_LONG(m) {
    const addr = m.memory.readWord(m.cpu.pc);
    m.cpu.advance();
    m.cpu.setILong(addr);
  },
};
