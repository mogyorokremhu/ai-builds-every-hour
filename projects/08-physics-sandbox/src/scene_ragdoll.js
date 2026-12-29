// Scene (task 10.6): a ragdoll. Torso, head, two-segment arms and legs, joined by revolute pins
// with angle limits so the limbs bend like a body instead of folding through themselves.
import { addBody } from './world.js';
import { createBody, DYNAMIC } from './body.js';
import { box, circle } from './shapes.js';
import { createRevoluteJoint } from './revolute_joint.js';
import { createJointList } from './joint.js';
import { registerScene, addGround } from './scenes.js';

/** Joint angle limits (radians, relative angle of the child to its parent) per joint name. */
export const RAGDOLL_LIMITS = {
  neck: [-0.5, 0.5],
  shoulderL: [-1.8, 1.8], shoulderR: [-1.8, 1.8],
  elbowL: [-2.4, 0], elbowR: [0, 2.4],
  hipL: [-1.2, 1.2], hipR: [-1.2, 1.2],
  kneeL: [-2.2, 0], kneeR: [0, 2.2],
};

/**
 * Build a ragdoll standing with its feet at `y` (default 0) centred on `x`.
 * `scale` scales every dimension. Returns { parts, joints, joint } where parts maps names to bodies
 * and joint maps joint names to joint objects.
 */
export function buildRagdoll(world, { x = 0, y = 0, scale = 1, density = 1 } = {}) {
  const joints = world.joints ?? (world.joints = createJointList());
  const s = scale;
  const legH = 0.45 * s, legW = 0.09 * s, armH = 0.3 * s, armW = 0.07 * s;
  const torsoH = 0.5 * s, torsoW = 0.2 * s, headR = 0.17 * s;
  const hipY = y + 2 * legH * 2;           // two leg segments of full length 2*legH
  const torsoY = hipY + torsoH;
  const neckY = hipY + 2 * torsoH;
  const parts = {};
  const mk = (name, px, py, hx, hy) => {
    parts[name] = addBody(world, createBody({ type: DYNAMIC, position: { x: px, y: py }, shapes: [box(hx, hy)], density }));
    return parts[name];
  };
  mk('torso', x, torsoY, torsoW, torsoH);
  parts.head = addBody(world, createBody({ type: DYNAMIC, position: { x, y: neckY + headR }, shapes: [circle(headR)], density }));
  const joint = {};
  const pin = (name, a, b, px, py) => {
    const [lo, hi] = RAGDOLL_LIMITS[name];
    joint[name] = joints.add(createRevoluteJoint(a, b, { x: px, y: py }, { enableLimit: true, lowerAngle: lo, upperAngle: hi }));
  };
  pin('neck', parts.torso, parts.head, x, neckY);
  for (const [side, dir] of [['L', -1], ['R', 1]]) {
    const ax = x + dir * (torsoW + armW), ay = neckY - armH * 0.3;
    mk('upperArm' + side, ax, ay - armH, armW, armH);
    mk('foreArm' + side, ax, ay - 3 * armH, armW * 0.9, armH);
    pin('shoulder' + side, parts.torso, parts['upperArm' + side], ax, ay);
    pin('elbow' + side, parts['upperArm' + side], parts['foreArm' + side], ax, ay - 2 * armH);
    const lx = x + dir * torsoW * 0.5;
    mk('thigh' + side, lx, hipY - legH, legW, legH);
    mk('shin' + side, lx, hipY - 3 * legH, legW * 0.9, legH);
    pin('hip' + side, parts.torso, parts['thigh' + side], lx, hipY);
    pin('knee' + side, parts['thigh' + side], parts['shin' + side], lx, hipY - 2 * legH);
  }
  return { parts, joints: Object.values(joint), joint };
}

/** Height of the head's centre (y). */
export const headHeight = (r) => r.parts.head.xf.p.y;

registerScene('ragdoll', (w, o = {}) => {
  addGround(w, 0);
  // dropped from a height so it crumples on landing
  return buildRagdoll(w, { y: o.height ?? 2, scale: o.scale ?? 1, x: o.x ?? 0 });
}, { title: 'Ragdoll', description: 'A jointed ragdoll with limited limbs, dropped onto the floor.' });
