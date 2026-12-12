// Timer opcodes (Fx07, Fx15, Fx18) and the wait-for-key opcode Fx0A.
export const timerOps = {
  /** Fx07: Vx = delay timer. */
  LD_VX_DT: (m, d) => m.cpu.setV(d.x, m.timers.delay),
  /** Fx15: delay timer = Vx. */
  LD_DT: (m, d) => { m.timers.delay = m.cpu.getV(d.x); },
  /** Fx18: sound timer = Vx. */
  LD_ST: (m, d) => { m.timers.sound = m.cpu.getV(d.x); },
  /** Fx0A: block until a key is down, then store it in Vx. Re-executes itself (PC rewinds) while idle. */
  LD_KEY: (m, d) => {
    const k = m.keypad.firstDown();
    if (k < 0) {
      m.cpu.setPc((m.cpu.pc - 2) & 0xfff);
      m.waitingForKey = true;
      return;
    }
    m.waitingForKey = false;
    m.cpu.setV(d.x, k);
  },
};
