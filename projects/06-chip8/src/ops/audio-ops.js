// XO-CHIP audio opcodes: F002 loads the 16-byte pattern at I, Fx3A sets the pitch from Vx.
export const audioOps = {
  /** F002: copy 16 bytes starting at I into the audio pattern buffer. */
  AUDIO_PATTERN(m) {
    m.audio.load(m.memory, m.cpu.I);
  },
  /** Fx3A: pitch register = Vx (rate = 4000 * 2^((Vx-64)/48) Hz). */
  PITCH(m, d) {
    m.audio.setPitch(m.cpu.getV(d.x));
  },
};
