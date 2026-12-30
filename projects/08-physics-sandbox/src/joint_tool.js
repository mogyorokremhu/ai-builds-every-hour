// Editor joint creation tool 12.5: click body A, click body B (or empty space for a world pin) -> joint.
import { pickAtScreen } from './picking.js';
import { createRevoluteJoint } from './revolute_joint.js';
import { createDistanceJoint } from './distance_joint.js';
import { createSpringJoint } from './spring_joint.js';
import { createRopeJoint } from './rope_joint.js';
import { createPrismaticJoint } from './prismatic_joint.js';
import { createBody, STATIC } from './body.js';
import { addBody } from './world.js';

export const JOINT_KINDS = Object.freeze(['revolute', 'distance', 'spring', 'rope', 'prismatic']);

const snapTo = (v, g) => (g > 0 ? Math.round(v / g) * g + 0 : v);

/** Pure joint factory: builds a joint of `kind` between two bodies from two world click points. */
export function buildJoint(kind, bodyA, bodyB, pA, pB, opts = {}) {
  switch (kind) {
    case 'revolute': return createRevoluteJoint(bodyA, bodyB, pA, opts);
    case 'distance': return createDistanceJoint(bodyA, bodyB, pA, pB, opts);
    case 'spring': return createSpringJoint(bodyA, bodyB, pA, pB, opts);
    case 'rope': return createRopeJoint(bodyA, bodyB, pA, pB, opts);
    case 'prismatic': {
      const dx = pB.x - pA.x, dy = pB.y - pA.y, len = Math.hypot(dx, dy);
      const axis = len > 1e-9 ? { x: dx / len, y: dy / len } : { x: 1, y: 0 };
      return createPrismaticJoint(bodyA, bodyB, pA, axis, opts);
    }
    default: throw new RangeError(`unknown joint kind: ${kind}`);
  }
}

/** Two-click joint tool. Empty space on the 2nd click pins to a hidden static anchor body. */
export class JointTool {
  constructor({ kind = 'revolute', grid = 0, allowGround = true } = {}) {
    Object.assign(this, { grid, allowGround });
    this.kind = JOINT_KINDS.includes(kind) ? kind : 'revolute';
    this.first = null; // { body, point }
    this.hover = null;
    this.reason = null;
  }

  setKind(kind) {
    if (!JOINT_KINDS.includes(kind)) throw new RangeError(`unknown joint kind: ${kind}`);
    this.kind = kind; this.cancel();
  }

  cancel() { this.first = null; this.hover = null; this.reason = null; }

  move(world, camera, sx, sy) {
    const p = camera.screenToWorld({ x: sx, y: sy });
    this.hover = { x: snapTo(p.x, this.grid), y: snapTo(p.y, this.grid) };
    return this.hover;
  }

  /** Click at a screen point. Returns {status: 'started'|'created'|'rejected', joint?, reason?}. */
  click(world, camera, sx, sy, opts = {}) {
    this.reason = null;
    const hit = pickAtScreen(world, camera, sx, sy);
    const raw = camera.screenToWorld({ x: sx, y: sy });
    const point = { x: snapTo(raw.x, this.grid), y: snapTo(raw.y, this.grid) };
    if (!this.first) {
      if (!hit) return this._reject('no-body');
      this.first = { body: hit.body, point };
      return { status: 'started', body: hit.body };
    }
    let bodyB = hit?.body ?? null;
    let ground = null;
    if (!bodyB) {
      if (!this.allowGround) return this._reject('no-body');
      ground = createBody({ type: STATIC, position: { x: point.x, y: point.y }, shapes: [] });
      bodyB = ground;
    }
    if (bodyB === this.first.body) return this._reject('same-body');
    let joint;
    try { joint = buildJoint(this.kind, this.first.body, bodyB, this.first.point, point, opts); }
    catch (e) { return this._reject('invalid', e.message); }
    if (ground) addBody(world, ground);
    const out = { status: 'created', joint, ground };
    this.cancel();
    return out;
  }

  _reject(reason, message) {
    this.reason = reason;
    return { status: 'rejected', reason, message };
  }

  /** Preview line from the first anchor to the hover point. */
  preview() {
    if (!this.first) return null;
    return { kind: this.kind, from: this.first.point, to: this.hover ?? this.first.point };
  }
}

/** Draw the in-progress joint line in screen space. */
export function drawJointPreview(ctx, tool, camera) {
  const pv = tool.preview();
  if (!pv) return;
  const a = camera.worldToScreen(pv.from), b = camera.worldToScreen(pv.to);
  ctx.save();
  ctx.strokeStyle = '#facc15'; ctx.lineWidth = 2;
  ctx.setLineDash(pv.kind === 'rope' ? [4, 4] : []);
  ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
  ctx.fillStyle = '#facc15'; ctx.fillRect(a.x - 3, a.y - 3, 6, 6);
  ctx.restore();
}
