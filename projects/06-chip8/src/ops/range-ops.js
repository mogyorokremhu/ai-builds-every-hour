// XO-CHIP register-range opcodes: 5xy2 stores Vx..Vy to memory at I, 5xy3 loads them back.
// The range may run downwards (x > y): registers are then visited in descending order, so the
// memory image is reversed. Unlike Fx55/Fx65, I is never changed (no increment quirk).
const span = (x, y) => (x <= y ? y - x : x - y);
const step = (x, y) => (x <= y ? 1 : -1);

export const rangeOps = {
  /** 5xy2: write Vx..Vy to memory[I], memory[I+1], ... */
  LD_RANGE_STORE(m, d) {
    const s = step(d.x, d.y);
    for (let k = 0; k <= span(d.x, d.y); k++) m.memory.write(m.cpu.I + k, m.cpu.getV(d.x + k * s));
  },
  /** 5xy3: read memory[I], memory[I+1], ... into Vx..Vy. */
  LD_RANGE_LOAD(m, d) {
    const s = step(d.x, d.y);
    for (let k = 0; k <= span(d.x, d.y); k++) m.cpu.setV(d.x + k * s, m.memory.read(m.cpu.I + k));
  },
};
