// Pre-solve hooks and one-way platforms (task 14.4).
// Hooks run after narrowphase and before the solver; they may disable a contact for this step.
// One-way platforms are built on top: a platform only blocks bodies that approach from its "up" side.

/** Create a hook hub. `oneWay` maps platform body id -> {up, tolerance, passing:Set}. */
export function createPresolve() {
  return { hooks: [], oneWay: new Map(), stats: { checked: 0, disabled: 0 } };
}

/** Register a hook (contact, ctx) => false to disable the contact. Returns an unsubscribe function. */
export function addPresolveHook(hub, fn) {
  hub.hooks.push(fn);
  return () => { const i = hub.hooks.indexOf(fn); if (i >= 0) hub.hooks.splice(i, 1); };
}

/** Mark a body as a one-way platform. `up` is the blocking direction in world space (default +y up). */
export function setOneWay(hub, bodyId, { up = { x: 0, y: 1 }, tolerance = 0.05, maxAngleDeg = 80 } = {}) {
  const len = Math.hypot(up.x, up.y) || 1;
  hub.oneWay.set(bodyId, {
    up: { x: up.x / len, y: up.y / len },
    tolerance,
    minDot: Math.cos((maxAngleDeg * Math.PI) / 180),
    passing: new Set(),
  });
}

/** Remove one-way behaviour from a body. */
export function clearOneWay(hub, bodyId) {
  hub.oneWay.delete(bodyId);
}

const dot = (a, b) => a.x * b.x + a.y * b.y;

/**
 * Decide whether the contact against a one-way platform should collide.
 * contact: {a, b, normal (from a to b), vel: {a:{x,y}, b:{x,y}}}
 */
function oneWayAllows(cfg, platformIsA, contact) {
  const other = platformIsA ? contact.b : contact.a;
  const n = platformIsA ? contact.normal : { x: -contact.normal.x, y: -contact.normal.y }; // platform -> other
  if (cfg.passing.has(other)) return false;
  const va = contact.vel?.a ?? { x: 0, y: 0 };
  const vb = contact.vel?.b ?? { x: 0, y: 0 };
  const vo = platformIsA ? vb : va;
  const vp = platformIsA ? va : vb;
  const approach = dot({ x: vo.x - vp.x, y: vo.y - vp.y }, cfg.up); // negative = moving into platform
  const fromFront = dot(n, cfg.up) >= cfg.minDot;
  if (!fromFront || approach > cfg.tolerance) {
    cfg.passing.add(other); // travelling through: keep ignoring until it separates
    return false;
  }
  return true;
}

/**
 * Run all hooks over this step's contacts. Returns the contacts that stay enabled.
 * Each contact is annotated with `enabled`; the input array is not modified.
 */
export function runPresolve(hub, contacts) {
  const live = new Set();
  const out = [];
  for (const c of contacts) {
    hub.stats.checked++;
    let enabled = true;
    for (const [pid, cfg] of hub.oneWay) {
      if (pid !== c.a && pid !== c.b) continue;
      const other = pid === c.a ? c.b : c.a;
      live.add(`${pid}:${other}`);
      if (!oneWayAllows(cfg, pid === c.a, c)) enabled = false;
    }
    if (enabled) for (const h of hub.hooks) if (h(c, hub) === false) { enabled = false; break; }
    if (enabled) out.push(c); else hub.stats.disabled++;
  }
  // bodies no longer touching a platform may collide with it again
  for (const [pid, cfg] of hub.oneWay) {
    for (const o of [...cfg.passing]) if (!live.has(`${pid}:${o}`)) cfg.passing.delete(o);
  }
  return out;
}
