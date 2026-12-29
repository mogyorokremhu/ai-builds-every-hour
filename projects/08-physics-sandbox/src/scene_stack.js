// Scenes (task 10.2): "stack" (a column of boxes) and "pyramid" (a triangular brick pyramid).
import { addBody } from './world.js';
import { createBody, DYNAMIC } from './body.js';
import { box } from './shapes.js';
import { registerScene, addGround } from './scenes.js';

/** Column of `n` boxes of half-size h stacked on the ground. Returns the bodies bottom-first. */
export function buildStack(world, n = 8, h = 0.5, x = 0) {
  const out = [];
  for (let i = 0; i < n; i++) {
    const b = createBody({ type: DYNAMIC, position: { x, y: h + i * (2 * h + 0.001) }, shapes: [box(h, h)] });
    out.push(addBody(world, b));
  }
  return out;
}

/** Pyramid with `rows` rows (rows boxes on the base row). Returns bodies row by row, bottom first. */
export function buildPyramid(world, rows = 8, h = 0.5, gap = 0.001) {
  const out = [];
  for (let r = 0; r < rows; r++) {
    const count = rows - r;
    const y = h + r * (2 * h + gap);
    const x0 = -(count - 1) * (h + gap / 2);
    for (let i = 0; i < count; i++) {
      out.push(addBody(world, createBody({ type: DYNAMIC, position: { x: x0 + i * (2 * h + gap), y }, shapes: [box(h, h)] })));
    }
  }
  return out;
}

registerScene('stack', (w, o = {}) => { addGround(w, 0); buildStack(w, o.count ?? 8); },
  { title: 'Box stack', description: 'Eight boxes piled in a tower.' });
registerScene('pyramid', (w, o = {}) => { addGround(w, 0); buildPyramid(w, o.rows ?? 8); },
  { title: 'Pyramid', description: 'A brick pyramid, 8 rows (36 boxes).' });
