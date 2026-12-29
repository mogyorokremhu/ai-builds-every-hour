// Scene (task 10.9): a funnel that drops a seeded mix of circles and boxes through a narrow neck.
// Two tilted static walls form the funnel; a catch tray below collects whatever falls through.
import { addBody } from './world.js';
import { createBody, DYNAMIC, STATIC } from './body.js';
import { box, circle } from './shapes.js';
import { mulberry32, range } from './rng.js';
import { registerScene, addGround } from './scenes.js';

/**
 * Build a funnel centred on `x`. Walls are thin static boxes tilted by `tilt` radians from vertical;
 * `neck` is the gap width at the bottom and `top` the y of the rim.
 * Returns { left, right, neckWidth, rimWidth }.
 */
export function buildFunnel(world, { x = 0, y = 3, rimHalf = 3, neck = 1.2, height = 3, thickness = 0.12 } = {}) {
  const dx = rimHalf - neck / 2;
  const len = Math.hypot(dx, height);
  const tilt = Math.atan2(dx, height); // angle from vertical
  const mid = (rimHalf + neck / 2) / 2;
  const wall = (side) => addBody(world, createBody({
    type: STATIC,
    position: { x: x + side * mid, y: y + height / 2 },
    angle: -side * tilt,
    shapes: [box(thickness, len / 2)],
  }));
  return { left: wall(-1), right: wall(1), neckWidth: neck, rimWidth: rimHalf * 2, tilt };
}

/** Drop `count` seeded shapes (alternating circles / boxes) in a loose grid above the funnel rim. */
export function dropShapes(world, { x = 0, y = 8, count = 20, spread = 2.4, seed = 7, maxSize = 0.3 } = {}) {
  const rng = mulberry32(seed);
  const cols = 5, out = [];
  for (let i = 0; i < count; i++) {
    const s = range(rng, 0.15, maxSize);
    const shape = i % 2 === 0 ? circle(s) : box(s, s);
    out.push(addBody(world, createBody({
      type: DYNAMIC,
      position: { x: x + ((i % cols) / (cols - 1) - 0.5) * 2 * spread + range(rng, -0.05, 0.05), y: y + Math.floor(i / cols) * 0.8 },
      angle: range(rng, 0, Math.PI),
      shapes: [shape], density: 1, restitution: 0.15,
    })));
  }
  return out;
}

/** Number of bodies whose centre is below height `yLine`. */
export const countBelow = (bodies, yLine) => bodies.filter((b) => b.xf.p.y < yLine).length;

registerScene('funnel', (w, o = {}) => {
  addGround(w, 0);
  const f = buildFunnel(w, { x: o.x ?? 0 });
  const shapes = dropShapes(w, { x: o.x ?? 0, seed: o.seed ?? 7 });
  return { funnel: f, shapes };
}, { title: 'Funnel', description: 'Seeded circles and boxes pour through a narrow funnel onto the floor.' });
