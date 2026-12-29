// Interaction 9.2: drag bodies with a mouse joint. A DragController grabs the picked body at
// the clicked point, moves the joint target with the pointer, and releases on pointer up.
import { createMouseJoint, setTarget, dragDistance } from './mouse_joint.js';
import { pickAtScreen, screenToWorldPoint } from './picking.js';
import { createBody, STATIC } from './body.js';

export class DragController {
  /**
   * @param joints a joint list (createJointList()) that the simulation steps
   * opts: { frequency, dampingRatio, maxForce, maxDistance } (maxDistance clamps how far the
   * target may stray from the grabbed point so a stuck body is not pulled through walls).
   */
  constructor(joints, opts = {}) {
    this.joints = joints;
    this.opts = opts;
    this.ground = createBody({ type: STATIC, position: { x: 0, y: 0 }, shapes: [] });
    this.joint = null;
  }

  get active() { return this.joint !== null; }
  get body() { return this.joint ? this.joint.bodyB : null; }

  /** Pointer down: try to grab a dynamic body. Returns true when something was grabbed. */
  begin(world, camera, sx, sy) {
    if (this.joint) this.end();
    const hit = pickAtScreen(world, camera, sx, sy, { skipStatic: true });
    if (!hit || hit.body.invMass <= 0) return false;
    const { frequency, dampingRatio, maxForce } = this.opts;
    this.joint = this.joints.add(createMouseJoint(this.ground, hit.body, hit.world,
      { frequency, dampingRatio, maxForce }));
    hit.body.awake = true;
    return true;
  }

  /** Pointer move: retarget the joint. Returns the world target or null when not dragging. */
  move(camera, sx, sy) {
    if (!this.joint) return null;
    const p = screenToWorldPoint(camera, sx, sy);
    const max = this.opts.maxDistance;
    if (max > 0) {
      const a = this.joint.bodyB.xf.p;
      const dx = p.x - a.x, dy = p.y - a.y, d = Math.hypot(dx, dy);
      if (d > max) { p.x = a.x + (dx / d) * max; p.y = a.y + (dy / d) * max; }
    }
    setTarget(this.joint, p);
    return p;
  }

  /** Distance between grabbed point and pointer (for drawing the rubber band). */
  stretch() { return this.joint ? dragDistance(this.joint) : 0; }

  /** Pointer up / cancel: remove the joint. Returns the released body or null. */
  end() {
    if (!this.joint) return null;
    const b = this.joint.bodyB;
    this.joints.remove(this.joint);
    this.joint = null;
    return b;
  }
}
