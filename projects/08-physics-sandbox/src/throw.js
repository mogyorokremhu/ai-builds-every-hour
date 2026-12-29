// Interaction 9.4: throw tool. Press on a dynamic body, drag to aim, release to fling it.
// The release velocity is proportional to the drag vector (pointer start -> pointer now),
// capped by maxSpeed. Dragging backwards like a slingshot is supported with `slingshot: true`.
import { pickAtScreen, screenToWorldPoint } from './picking.js';

export class ThrowTool {
  /** opts: { strength (1/s, default 6), maxSpeed (m/s, default 40), slingshot (default false), spin (rad/s per m/s, default 0) } */
  constructor(opts = {}) {
    this.strength = opts.strength ?? 6;
    this.maxSpeed = opts.maxSpeed ?? 40;
    this.slingshot = !!opts.slingshot;
    this.spin = opts.spin ?? 0;
    this.body = null;
    this.start = null;
    this.current = null;
  }

  get active() { return this.body !== null; }

  /** Pointer down: pick a dynamic body. Returns true when one was picked. */
  begin(world, camera, sx, sy) {
    const hit = pickAtScreen(world, camera, sx, sy, { skipStatic: true });
    if (!hit || hit.body.invMass <= 0) return false;
    this.body = hit.body;
    this.start = hit.world;
    this.current = { ...hit.world };
    return true;
  }

  /** Pointer move: update the aim point. Returns the predicted launch velocity or null. */
  move(camera, sx, sy) {
    if (!this.body) return null;
    this.current = screenToWorldPoint(camera, sx, sy);
    return this.velocity();
  }

  /** Launch velocity implied by the current drag, speed-clamped. */
  velocity() {
    if (!this.body) return { x: 0, y: 0 };
    const k = this.slingshot ? -this.strength : this.strength;
    let vx = (this.current.x - this.start.x) * k;
    let vy = (this.current.y - this.start.y) * k;
    const s = Math.hypot(vx, vy);
    if (s > this.maxSpeed) { vx *= this.maxSpeed / s; vy *= this.maxSpeed / s; }
    return { x: vx, y: vy };
  }

  /** Points of a ballistic preview arc under `gravity` ({x,y}); n points spaced dt apart. */
  preview(gravity, n = 20, dt = 0.05) {
    if (!this.body) return [];
    const v = this.velocity(), g = this.body.gravityScale ?? 1;
    const out = [];
    for (let i = 1; i <= n; i++) {
      const t = i * dt;
      out.push({
        x: this.start.x + v.x * t + 0.5 * gravity.x * g * t * t,
        y: this.start.y + v.y * t + 0.5 * gravity.y * g * t * t,
      });
    }
    return out;
  }

  /** Pointer up: apply the velocity and wake the body. Returns { body, velocity } or null. */
  release() {
    if (!this.body) return null;
    const body = this.body, velocity = this.velocity();
    body.v.x = velocity.x; body.v.y = velocity.y;
    body.w = this.spin * velocity.x;
    body.awake = true;
    this.cancel();
    return { body, velocity };
  }

  /** Abort the throw without changing the body. */
  cancel() { this.body = null; this.start = null; this.current = null; }
}
