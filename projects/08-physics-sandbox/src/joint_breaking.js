// Task 14.5: joint breaking force threshold.
// A monitor watches joints after each solve. A joint breaks when its reaction force (impulse/dt)
// stays above `force` for at least `sustain` seconds, or when accumulated fatigue passes 1.
// Stress ratio (load / threshold) is exposed so renderers can tint stressed joints.

const DEFAULT_RULE = Object.freeze({ force: Infinity, sustain: 0, fatigue: 0, fatigueFloor: 0.5 });

/** Create a monitor. `onBreak(joint, info)` fires once per joint when it breaks. */
export function createBreakMonitor({ onBreak = null } = {}) {
  return { rules: new Map(), state: new Map(), onBreak, broken: [], time: 0 };
}

/**
 * Set the break rule of a joint.
 * force: load threshold (force units). sustain: seconds the load must stay above it.
 * fatigue: damage per second per unit of (load/force - floor) once above fatigueFloor*force.
 */
export function setBreakRule(mon, joint, rule = {}) {
  const r = { ...DEFAULT_RULE, ...rule };
  if (!(r.force > 0)) throw new RangeError('force threshold must be positive');
  if (r.sustain < 0 || r.fatigue < 0) throw new RangeError('sustain and fatigue must be >= 0');
  mon.rules.set(joint, r);
  mon.state.set(joint, { over: 0, damage: 0, peak: 0, load: 0 });
  joint.breakForce = r.force; // keeps the instant check in joint.js consistent
  return r;
}

export function clearBreakRule(mon, joint) {
  mon.rules.delete(joint);
  mon.state.delete(joint);
  joint.breakForce = Infinity;
}

/** Current load of a joint in force units: |lastImpulse| / dt. */
export const jointLoad = (joint, dt) => (dt > 0 ? Math.abs(joint.lastImpulse) / dt : 0);

/** load/threshold, 0 when no rule. Values >= 1 mean over threshold. */
export function stressRatio(mon, joint) {
  const r = mon.rules.get(joint), s = mon.state.get(joint);
  return r && s ? s.load / r.force : 0;
}

/** Fatigue damage in [0,1] (1 = failed). */
export const damageOf = (mon, joint) => mon.state.get(joint)?.damage ?? 0;

/** Advance the monitor one step. Returns the joints that broke during this step. */
export function stepBreakMonitor(mon, dt) {
  mon.time += dt;
  const out = [];
  for (const [joint, r] of mon.rules) {
    if (joint.broken) continue;
    const s = mon.state.get(joint);
    s.load = jointLoad(joint, dt);
    s.peak = Math.max(s.peak, s.load);
    let reason = null;
    if (s.load > r.force) {
      s.over += dt;
      if (s.over >= r.sustain) reason = 'force';
    } else s.over = 0;
    if (r.fatigue > 0 && s.load > r.fatigueFloor * r.force) {
      s.damage = Math.min(1, s.damage + r.fatigue * (s.load / r.force - r.fatigueFloor) * dt);
      if (!reason && s.damage >= 1) reason = 'fatigue';
    }
    if (reason) {
      joint.broken = true;
      const info = { reason, load: s.load, peak: s.peak, time: mon.time, damage: s.damage };
      mon.broken.push({ joint, ...info });
      out.push(joint);
      mon.onBreak?.(joint, info);
    }
  }
  return out;
}

/** Heat colour for a stress ratio: grey -> yellow -> red. */
export function stressColor(ratio) {
  const t = Math.max(0, Math.min(1, ratio));
  const r = Math.round(150 + 105 * t);
  const g = Math.round(150 + (t < 0.5 ? 90 * t * 2 : 90 - 190 * (t - 0.5) * 2) * (t < 0.5 ? 1 : 1));
  const b = Math.round(150 * (1 - t));
  return `rgb(${r},${Math.max(0, Math.min(255, g))},${b})`;
}
