// Scene (task 10.3): a domino run. A row of tall thin boxes with the first one tipped by a push.
import { addBody } from './world.js';
import { createBody, DYNAMIC } from './body.js';
import { box } from './shapes.js';
import { registerScene, addGround } from './scenes.js';

/**
 * Row of `n` dominoes standing on the ground, left to right, `spacing` apart (centre to centre).
 * Each is hw x hh half-size. The first gets an angular + linear kick so the chain starts.
 * Returns the bodies left-to-right.
 */
export function buildDominoes(world, n = 20, { hw = 0.1, hh = 0.6, spacing = 0.55, x0 = -5, push = 1.5 } = {}) {
  const out = [];
  for (let i = 0; i < n; i++) {
    const b = createBody({
      type: DYNAMIC,
      position: { x: x0 + i * spacing, y: hh + 0.001 },
      shapes: [box(hw, hh)],
      linearVelocity: i === 0 ? { x: push, y: 0 } : undefined,
      angularVelocity: i === 0 ? -push : 0,
    });
    out.push(addBody(world, b));
  }
  return out;
}

/** Total length of a run of n dominoes at the given spacing. */
export const runLength = (n, spacing = 0.55) => Math.max(0, n - 1) * spacing;

registerScene('dominoes', (w, o = {}) => { addGround(w, 0); buildDominoes(w, o.count ?? 20); },
  { title: 'Domino run', description: 'Twenty dominoes toppled by a push on the first.' });
