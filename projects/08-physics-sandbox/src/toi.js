// Phase 15.3: time-of-impact for fast circles via conservative advancement.
// A circle moving with constant velocity is advanced by the largest step that provably cannot hit the target:
// dt = gap / closingSpeed, where gap is the current surface distance. Repeating converges on the first touch.
import { distToWall, discreteDetector } from './tunneling_suite.js';

/** Surface gap between a circle (centre p, radius r) and a static box; negative when overlapping. */
export function circleBoxGap(p, r, box) {
  const dx = Math.abs(p.x - box.x) - box.hx;
  const dy = Math.abs(p.y - box.y) - box.hy;
  if (dx <= 0 && dy <= 0) return Math.max(dx, dy) - r; // centre inside the box
  return Math.hypot(Math.max(dx, 0), Math.max(dy, 0)) - r;
}

/** Unit direction from the box towards the circle centre (closest-point direction); falls back to +x. */
export function circleBoxNormal(p, box) {
  const cx = Math.min(Math.max(p.x, box.x - box.hx), box.x + box.hx);
  const cy = Math.min(Math.max(p.y, box.y - box.hy), box.y + box.hy);
  const nx = p.x - cx, ny = p.y - cy, len = Math.hypot(nx, ny);
  if (len < 1e-12) return { x: 1, y: 0 };
  return { x: nx / len, y: ny / len };
}

/**
 * Time of impact of a moving circle against a static box over t in [0, 1] of the step.
 * @param {{x:number,y:number}} from circle centre at t=0
 * @param {{x:number,y:number}} to circle centre at t=1
 * @returns {{hit:boolean, t:number, point:{x:number,y:number}, normal:{x:number,y:number}, iterations:number}}
 */
export function circleBoxTOI(from, to, r, box, { tolerance = 1e-4, maxIterations = 64 } = {}) {
  const vx = to.x - from.x, vy = to.y - from.y;
  const travel = Math.hypot(vx, vy);
  const at = (t) => ({ x: from.x + vx * t, y: from.y + vy * t });
  let gap = circleBoxGap(from, r, box);
  if (gap <= tolerance) return { hit: true, t: 0, point: from, normal: circleBoxNormal(from, box), iterations: 0 };
  if (travel === 0) return { hit: false, t: 1, point: to, normal: { x: 0, y: 0 }, iterations: 0 };
  let t = 0;
  for (let i = 1; i <= maxIterations; i++) {
    const p = at(t);
    gap = circleBoxGap(p, r, box);
    if (gap <= tolerance) return { hit: true, t, point: p, normal: circleBoxNormal(p, box), iterations: i };
    // The closing speed can never exceed the full speed, so gap/travel (in step units) is always safe.
    t += gap / travel;
    if (t > 1) return { hit: false, t: 1, point: to, normal: { x: 0, y: 0 }, iterations: i };
  }
  const p = at(t);
  return { hit: t <= 1, t: Math.min(t, 1), point: p, normal: circleBoxNormal(p, box), iterations: maxIterations };
}

/** Time of impact of two moving circles (relative motion), as a segment-vs-circle test on the relative path. */
export function circleCircleTOI(a0, a1, ra, b0, b1, rb) {
  const rx = a0.x - b0.x, ry = a0.y - b0.y;
  const vx = (a1.x - a0.x) - (b1.x - b0.x), vy = (a1.y - a0.y) - (b1.y - b0.y);
  const R = ra + rb;
  const c = rx * rx + ry * ry - R * R;
  if (c <= 0) return { hit: true, t: 0 };
  const a = vx * vx + vy * vy;
  const b = rx * vx + ry * vy;
  if (a === 0 || b >= 0) return { hit: false, t: 1 };
  const disc = b * b - a * c;
  if (disc < 0) return { hit: false, t: 1 };
  const t = (-b - Math.sqrt(disc)) / a;
  return t >= 0 && t <= 1 ? { hit: true, t } : { hit: false, t: 1 };
}

/** Tunneling-suite detector backed by conservative advancement. */
export function toiDetector(from, to, r, wall) {
  return circleBoxTOI(from, to, r, wall).hit;
}

/** Move a circle to its impact point if it would hit; otherwise to `to`. Returns the new centre and hit info. */
export function advanceToImpact(from, to, r, box, skin = 1e-3) {
  const toi = circleBoxTOI(from, to, r, box);
  if (!toi.hit) return { pos: to, toi };
  const t = Math.max(0, toi.t - skin / Math.max(Math.hypot(to.x - from.x, to.y - from.y), 1e-12));
  return { pos: { x: from.x + (to.x - from.x) * t, y: from.y + (to.y - from.y) * t }, toi };
}

export { distToWall, discreteDetector };
