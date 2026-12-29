// Scene (task 10.4): Newton's cradle. Balls hang from a static beam on rigid distance joints;
// the first ball is pulled aside so it swings into the row. Joints live on `world.joints`.
import { addBody } from './world.js';
import { createBody, DYNAMIC, STATIC } from './body.js';
import { circle, box } from './shapes.js';
import { createDistanceJoint } from './distance_joint.js';
import { createJointList } from './joint.js';
import { registerScene, addGround } from './scenes.js';

/** Horizontal x positions of `n` balls of radius r, with a tiny gap so they only touch on impact. */
export function ballXs(n, r = 0.4, gap = 0.001, x0 = 0) {
  const step = 2 * r + gap;
  const start = x0 - ((n - 1) * step) / 2;
  return Array.from({ length: n }, (_, i) => start + i * step);
}

/** Pendulum start position: ball pulled aside by `angle` radians on a string of `len`, pivot at (px, py). */
export function pulledPosition(px, py, len, angle) {
  return { x: px - len * Math.sin(angle), y: py - len * Math.cos(angle) };
}

/**
 * Build a cradle: a static beam, `n` balls on strings of length `len`, `lifted` balls pulled aside.
 * Returns { beam, balls, joints } and sets world.joints to the joint list.
 */
export function buildCradle(world, n = 5, { r = 0.4, len = 3, top = 5, lifted = 1, angle = 0.9, restitution = 1 } = {}) {
  const joints = world.joints ?? (world.joints = createJointList());
  const beam = addBody(world, createBody({ type: STATIC, position: { x: 0, y: top + 0.1 }, shapes: [box(n * r + 0.5, 0.1)] }));
  const xs = ballXs(n, r);
  const balls = [], made = [];
  xs.forEach((x, i) => {
    const pulled = i < lifted;
    const pos = pulled ? pulledPosition(x, top, len, angle) : { x, y: top - len };
    const b = createBody({ type: DYNAMIC, position: pos, shapes: [circle(r)], density: 1 });
    b.restitution = restitution;
    addBody(world, b);
    balls.push(b);
    made.push(joints.add(createDistanceJoint(beam, b, { x, y: top }, pos, { length: len })));
  });
  return { beam, balls, joints: made };
}

registerScene('cradle', (w, o = {}) => { addGround(w, 0); buildCradle(w, o.count ?? 5, o); },
  { title: "Newton's cradle", description: 'Five hanging balls; the leftmost is released to knock the row.' });
