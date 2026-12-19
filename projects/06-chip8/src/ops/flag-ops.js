// SUPER-CHIP persistent flag registers: Fx75 stores V0..Vx, Fx85 loads them back.
// The flags live on the machine (not the CPU) so they survive reset(), like the HP48 RPL user flags.
export const flagOps = {
  /** Fx75: save V0..Vx into the flag registers (x is 0..15; classic SUPER-CHIP allowed 0..7). */
  LD_FLAGS_STORE(m, d) {
    for (let r = 0; r <= d.x; r++) m.flags[r] = m.cpu.getV(r);
  },
  /** Fx85: load V0..Vx from the flag registers. */
  LD_FLAGS_LOAD(m, d) {
    for (let r = 0; r <= d.x; r++) m.cpu.setV(r, m.flags[r]);
  },
};
