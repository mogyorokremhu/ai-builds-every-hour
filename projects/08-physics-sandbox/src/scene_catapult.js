// Scene (task 10.8): a lever catapult. A plank arm pivots on a static fulcrum (revolute joint with
// angle limits). A heavy counterweight on the short end drops, flinging the payload from the long end.
import { addBody } from './world.js';
import { createBody, DYNAMIC, STATIC } from './body.js';
import { box, circle } from './shapes.js';
import { createRevoluteJoint } from './revolute_joint.js';
import { createJointList } from './joint.js';
import { registerScene, addGround } from './scenes.js';

/**
 * Build a catapult standing on ground level `y`, fulcrum above `x`, already cocked: the whole
 * arm assembly is rotated counter-clockwise by `cockAngle` so the long end (payload, on the left)
 * is low and the counterweight (right) is high. The joint's angle is measured from this cocked pose,
 * so firing swings it negative down to `-swing`.
 * opts: { armLength, pivotHeight, weightSize, weightDensity, payloadRadius, cockAngle, swing, scale }
 * Returns { arm, weight, payload, pivot, joint, base }.
 */
export function buildCatapult(world, {
  x = 0, y = 0, scale = 1, armLength = 6, pivotHeight = 2.6, weightSize = 0.7,
  weightDensity = 12, payloadRadius = 0.25, cockAngle = 0.4, swing = 1.2,
} = {}) {
  const joints = world.joints ?? (world.joints = createJointList());
  const L = armLength * scale, h = pivotHeight * scale, ws = weightSize * scale, pr = payloadRadius * scale;
  const px = x, py = y + h;
  const cs = Math.cos(cockAngle), sn = Math.sin(cockAngle);
  // place a point given in the un-rotated pose (offsets from the pivot) into the cocked pose
  const at = (dx, dy) => ({ x: px + dx * cs - dy * sn, y: py + dx * sn + dy * cs });
  const base = addBody(world, createBody({
    type: STATIC, position: { x: px, y: y + h / 2 }, shapes: [box(0.25 * scale, h / 2)],
  }));
  // pivot sits 1/3 along the arm from the weight end: long side 2/3 L (left), short side 1/3 L (right)
  const arm = addBody(world, createBody({
    type: DYNAMIC, position: at(-L / 6, 0), angle: cockAngle, shapes: [box(L / 2, 0.1 * scale)], density: 1,
  }));
  const weight = addBody(world, createBody({
    type: DYNAMIC, position: at(L / 3 - ws, 0.1 * scale + ws), angle: cockAngle, shapes: [box(ws, ws)], density: weightDensity,
  }));
  const payload = addBody(world, createBody({
    type: DYNAMIC, position: at(-(2 * L) / 3 + pr * 2, 0.1 * scale + pr), shapes: [circle(pr)], density: 1, restitution: 0.2,
  }));
  const joint = joints.add(createRevoluteJoint(base, arm, { x: px, y: py }, {
    enableLimit: true, lowerAngle: -swing, upperAngle: 0.05,
  }));
  return { arm, weight, payload, pivot: { x: px, y: py }, joint, base };
}

/** Payload speed (m/s). */
export const payloadSpeed = (c) => Math.hypot(c.payload.v.x, c.payload.v.y);

/** Mechanical advantage of the lever: long arm over short arm. */
export const leverRatio = (c) => Math.hypot(c.payload.xf.p.x - c.pivot.x, c.payload.xf.p.y - c.pivot.y)
  / Math.hypot(c.weight.xf.p.x - c.pivot.x, c.weight.xf.p.y - c.pivot.y);

registerScene('catapult', (w, o = {}) => {
  addGround(w, 0);
  const c = buildCatapult(w, { x: o.x ?? -4 });
  // a stack of boxes as the target
  for (let i = 0; i < 3; i++) addBody(w, createBody({ type: DYNAMIC, position: { x: 8, y: 0.4 + i * 0.8 }, shapes: [box(0.4, 0.4)], density: 0.6 }));
  return c;
}, { title: 'Catapult', description: 'A counterweight lever with a ball cocked on the long arm, aimed at a tower of boxes.' });
