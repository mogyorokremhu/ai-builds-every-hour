// Phase 15.6: stacking stability benchmarks. Builds towers and pyramids, steps them, and reports how far
// they drift, whether they topple and how much energy they hold, so solver changes can be compared.
import { createWorld, stepWorld } from './world.js';
import { addGround } from './scenes.js';
import { buildStack, buildPyramid } from './scene_stack.js';

/** Largest horizontal offset of any body from its starting x, and the lowest height lost (start y - end y). */
function drift(bodies, start) {
  let dx = 0, sink = 0;
  bodies.forEach((b, i) => {
    dx = Math.max(dx, Math.abs(b.xf.p.x - start[i].x));
    sink = Math.max(sink, start[i].y - b.xf.p.y);
  });
  return { maxDrift: dx, maxSink: sink };
}

/** Kinetic energy proxy: sum of 0.5*(vx^2+vy^2) over the bodies (unit mass), so tests need no mass lookup. */
export function motionEnergy(bodies) {
  let e = 0;
  for (const b of bodies) e += 0.5 * (b.v.x * b.v.x + b.v.y * b.v.y);
  return e;
}

/**
 * Run one benchmark. `stepFn(world, dt)` is the pipeline under test (default: plain stepWorld, which has
 * no contacts, so towers just fall: a useful failing baseline). Swap in a full collide+solve step to score it.
 * kind: 'stack' | 'pyramid'; size: boxes or rows.
 * Returns { kind, size, steps, stable, maxDrift, maxSink, finalEnergy, settleStep }.
 * `stable` means maxDrift < tolDrift and maxSink < tolSink.
 * settleStep is the first step after which motionEnergy stays below 1e-4 (or -1 if never).
 */
export function runStackBench({ kind = 'stack', size = 8, steps = 600, dt = 1 / 60, tolDrift = 0.25, tolSink = 0.25, stepFn = stepWorld } = {}) {
  const w = createWorld();
  addGround(w, 0);
  const bodies = kind === 'pyramid' ? buildPyramid(w, size) : buildStack(w, size);
  const start = bodies.map((b) => ({ x: b.xf.p.x, y: b.xf.p.y }));
  let settleStep = -1;
  for (let i = 0; i < steps; i++) {
    stepFn(w, dt);
    if (motionEnergy(bodies) < 1e-4) { if (settleStep < 0) settleStep = i + 1; } else settleStep = -1;
  }
  const d = drift(bodies, start);
  return { kind, size, steps, ...d, finalEnergy: motionEnergy(bodies), settleStep, stable: d.maxDrift < tolDrift && d.maxSink < tolSink };
}

/** Reference stepper that holds every body still (an ideal rigid pile): the best score the harness can give. */
export function pinnedStep(world, dt) {
  for (const b of world.bodies) { b.v.x = 0; b.v.y = 0; b.w = 0; }
  world.time += dt;
  world.stepCount++;
}

/** Standard suite: towers of 4/8/12 boxes and pyramids of 4/6 rows. */
export const STANDARD_CASES = [
  { kind: 'stack', size: 4 }, { kind: 'stack', size: 8 }, { kind: 'stack', size: 12 },
  { kind: 'pyramid', size: 4 }, { kind: 'pyramid', size: 6 },
];

export function runSuite(cases = STANDARD_CASES, opts = {}) {
  return cases.map((c) => runStackBench({ ...c, ...opts }));
}

/** Largest tower (up to maxSize) that stays stable; probes upward and stops at the first failure. */
export function maxStableStack(maxSize = 20, opts = {}) {
  let best = 0;
  for (let n = 2; n <= maxSize; n++) {
    if (!runStackBench({ kind: 'stack', size: n, ...opts }).stable) break;
    best = n;
  }
  return best;
}

/** Plain-text table of suite results. */
export function formatReport(results) {
  const lines = ['case          drift   sink    energy     settle  ok'];
  for (const r of results) {
    lines.push(`${(r.kind + ' ' + r.size).padEnd(13)} ${r.maxDrift.toFixed(3).padStart(6)}  ${r.maxSink.toFixed(3).padStart(6)}  ${r.finalEnergy.toExponential(1).padStart(8)}  ${String(r.settleStep).padStart(6)}  ${r.stable ? 'yes' : 'NO'}`);
  }
  return lines.join('\n');
}
