// Watchpoints: stop when a register or memory byte changes (or hits a value).
const REG_NAMES = ['I', 'DT', 'ST'];

/** Parse "V3", "I", "DT", "ST" or a number/"0x300" into a watch target. */
export function parseTarget(spec) {
  if (typeof spec === 'number') return { kind: 'mem', addr: spec & 0xfff, label: '0x' + (spec & 0xfff).toString(16).padStart(3, '0') };
  const s = String(spec).trim().toUpperCase();
  const v = /^V([0-9A-F])$/.exec(s);
  if (v) return { kind: 'reg', name: 'V' + v[1], index: parseInt(v[1], 16), label: 'V' + v[1] };
  if (REG_NAMES.includes(s)) return { kind: 'reg', name: s, label: s };
  if (/^(0X[0-9A-F]+|\d+)$/.test(s)) return parseTarget(Number(s));
  throw new Error(`bad watch target: ${spec}`);
}

function read(m, t) {
  if (t.kind === 'mem') return m.memory.read(t.addr);
  if (t.name === 'I') return m.cpu.I;
  if (t.name === 'DT') return m.timers.delay;
  if (t.name === 'ST') return m.timers.sound;
  return m.cpu.V[t.index];
}

export class Watchpoints {
  constructor(machine) {
    this.machine = machine;
    this.items = new Map(); // label -> { target, last, equals, enabled, hits }
  }

  /** Watch `spec`; `equals` (optional) only reports when the new value equals it. */
  add(spec, equals = null) {
    const target = parseTarget(spec);
    this.items.set(target.label, { target, last: read(this.machine, target), equals, enabled: true, hits: 0 });
    return target.label;
  }

  remove(spec) { return this.items.delete(parseTarget(spec).label); }
  clear() { this.items.clear(); }
  list() { return [...this.items.keys()]; }

  setEnabled(spec, on) {
    const w = this.items.get(parseTarget(spec).label);
    if (w) { w.enabled = !!on; w.last = read(this.machine, w.target); }
    return !!w;
  }

  /** Compare against the last seen values; returns changes [{label, from, to}] and updates the baseline. */
  check() {
    const out = [];
    for (const [label, w] of this.items) {
      const now = read(this.machine, w.target);
      const before = w.last;
      w.last = now;
      if (!w.enabled || now === before) continue;
      if (w.equals !== null && now !== w.equals) continue;
      w.hits++;
      out.push({ label, from: before, to: now });
    }
    return out;
  }
}
