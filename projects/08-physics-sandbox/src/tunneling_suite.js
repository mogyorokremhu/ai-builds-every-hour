// Phase 15.1: tunneling test suite. A fast circle flies at a thin static wall; a detector decides, step by step,
// whether contact was noticed. The harness reports whether the circle ended up on the far side unnoticed (tunneled).
// Detectors are pluggable so later tasks (substepping, TOI, speculative contacts) can be scored with the same cases.
import { raycastPolygon } from './raycast.js';

/** Distance from point p to an axis-aligned wall centred at c with half extents (hx, hy); 0 inside. */
export function distToWall(p, wall) {
  const dx = Math.max(Math.abs(p.x - wall.x) - wall.hx, 0);
  const dy = Math.max(Math.abs(p.y - wall.y) - wall.hy, 0);
  return Math.hypot(dx, dy);
}

/** Discrete detector: contact only if the end-of-step circle overlaps the wall. */
export const discreteDetector = (from, to, r, wall) => distToWall(to, wall) <= r;

/** Swept detector: ray from old to new centre against the wall grown by the radius (conservative for the flat faces). */
export function sweptDetector(from, to, r, wall) {
  if (distToWall(to, wall) <= r || distToWall(from, wall) <= r) return true;
  const hx = wall.hx + r, hy = wall.hy + r;
  const verts = [
    { x: wall.x - hx, y: wall.y - hy }, { x: wall.x + hx, y: wall.y - hy },
    { x: wall.x + hx, y: wall.y + hy }, { x: wall.x - hx, y: wall.y + hy },
  ];
  const dir = { x: to.x - from.x, y: to.y - from.y };
  return raycastPolygon(from, dir, 1, verts) !== null;
}

/**
 * Fire a circle (radius r) along +x from x0 at `speed` toward a wall `thickness` thick centred at x = wallX.
 * @returns {{tunneled:boolean, detected:boolean, step:number, endX:number}}
 */
export function runTunnelCase({ speed, thickness, r = 0.25, dt = 1 / 60, wallX = 10, x0 = 0.37, y = 0, wallHeight = 20, maxSteps = 5000, detector = discreteDetector }) {
  const wall = { x: wallX, y: 0, hx: thickness / 2, hy: wallHeight / 2 };
  let pos = { x: x0, y };
  for (let step = 1; step <= maxSteps; step++) {
    const next = { x: pos.x + speed * dt, y };
    if (detector(pos, next, r, wall)) return { tunneled: false, detected: true, step, endX: next.x };
    pos = next;
    if (pos.x - r > wall.x + wall.hx) return { tunneled: true, detected: false, step, endX: pos.x };
  }
  return { tunneled: false, detected: false, step: maxSteps, endX: pos.x };
}

/** Largest per-step travel (speed*dt) that the discrete test provably cannot skip over: thickness + 2r. */
export const discreteSafeTravel = (thickness, r) => thickness + 2 * r;

/** Sweep a list of speeds and report each outcome for a detector. */
export function speedSweep(speeds, opts = {}) {
  return speeds.map((speed) => ({ speed, ...runTunnelCase({ ...opts, speed }) }));
}

/** Slowest tested speed at which the detector first lets the circle through (null if none do). */
export function firstTunnelSpeed(speeds, opts = {}) {
  const hit = speedSweep(speeds, opts).find((o) => o.tunneled);
  return hit ? hit.speed : null;
}

/** Standard cases: [name, thickness, radius, speed]. Names describe expected discrete behaviour. */
export const STANDARD_CASES = [
  { name: 'slow ball, thick wall', thickness: 1, r: 0.25, speed: 5 },
  { name: 'bullet, thin wall', thickness: 0.1, r: 0.1, speed: 120 },
  { name: 'rocket, paper wall', thickness: 0.02, r: 0.05, speed: 600 },
  { name: 'just under safe travel', thickness: 0.5, r: 0.25, speed: (discreteSafeTravel(0.5, 0.25) * 60) * 0.95 },
  { name: 'just over safe travel', thickness: 0.5, r: 0.25, speed: (discreteSafeTravel(0.5, 0.25) * 60) * 1.2, x0: 1.0 },
];

/** Run STANDARD_CASES through a detector; returns rows plus a tunnel count. */
export function runStandardCases(detector = discreteDetector) {
  const rows = STANDARD_CASES.map((c) => ({ name: c.name, ...runTunnelCase({ ...c, detector }) }));
  return { rows, tunnelCount: rows.filter((r) => r.tunneled).length };
}

/** Text report for the sandbox event log / console. */
export function tunnelReport(result) {
  return result.rows.map((r) => `${r.tunneled ? 'TUNNELED' : 'caught  '} ${r.name} (step ${r.step})`).join('\n');
}
