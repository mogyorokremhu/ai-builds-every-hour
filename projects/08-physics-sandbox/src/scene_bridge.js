// Scene (task 10.5): hanging chain and plank bridge. Links are boxes joined by revolute pins;
// the ends are pinned to static posts. Joints live on `world.joints`.
import { addBody } from './world.js';
import { createBody, DYNAMIC, STATIC } from './body.js';
import { box, circle } from './shapes.js';
import { createRevoluteJoint } from './revolute_joint.js';
import { createJointList } from './joint.js';
import { registerScene, addGround } from './scenes.js';

/** Centre x of each of `n` planks of width `w` spanning from x0 (left edge of the first plank). */
export function plankCentres(n, w, x0) {
  return Array.from({ length: n }, (_, i) => x0 + w * (i + 0.5));
}

/**
 * Build a plank bridge between two static posts at height `y`.
 * `n` planks of length `w` and thickness `t`; plank i and i+1 share a pin at their touching edge.
 * Returns { posts, planks, joints } (joints = n + 1: both ends are pinned to the posts).
 */
export function buildBridge(world, n = 10, { w = 0.8, t = 0.1, y = 6, x0 = null } = {}) {
  const joints = world.joints ?? (world.joints = createJointList());
  const span = n * w;
  const left = x0 ?? -span / 2;
  const post = (x) => addBody(world, createBody({ type: STATIC, position: { x, y: y - 1 }, shapes: [box(0.25, 1)] }));
  const posts = [post(left - 0.25), post(left + span + 0.25)];
  const planks = plankCentres(n, w, left).map((x) =>
    addBody(world, createBody({ type: DYNAMIC, position: { x, y }, shapes: [box(w / 2, t)], density: 1 })));
  const made = [];
  made.push(joints.add(createRevoluteJoint(posts[0], planks[0], { x: left, y })));
  for (let i = 0; i < n - 1; i++) made.push(joints.add(createRevoluteJoint(planks[i], planks[i + 1], { x: left + w * (i + 1), y })));
  made.push(joints.add(createRevoluteJoint(planks[n - 1], posts[1], { x: left + span, y })));
  return { posts, planks, joints: made };
}

/** Hanging chain: one end pinned to a static anchor, `n` ball links below it. */
export function buildChain(world, n = 8, { x = -6, y = 9, r = 0.18, spacing = 0.5 } = {}) {
  const joints = world.joints ?? (world.joints = createJointList());
  const anchor = addBody(world, createBody({ type: STATIC, position: { x, y }, shapes: [circle(0.12)] }));
  const links = [], made = [];
  let prev = anchor;
  for (let i = 0; i < n; i++) {
    const py = y - spacing * (i + 0.5);
    const b = addBody(world, createBody({ type: DYNAMIC, position: { x, y: py }, shapes: [box(0.08, spacing / 2)], density: 1 }));
    made.push(joints.add(createRevoluteJoint(prev, b, { x, y: y - spacing * i })));
    links.push(b); prev = b;
  }
  return { anchor, links, joints: made };
}

registerScene('bridge', (w, o = {}) => {
  addGround(w, 0);
  const br = buildBridge(w, o.planks ?? 10, o);
  buildChain(w, o.links ?? 8);
  // a heavy ball dropped on the middle of the bridge
  const ball = addBody(w, createBody({ type: DYNAMIC, position: { x: 0, y: 9 }, shapes: [circle(0.5)], density: 2 }));
  return { ...br, ball };
}, { title: 'Chain and bridge', description: 'A plank bridge on pins, a hanging chain, and a heavy ball to drop on it.' });
