import test from 'node:test';
import assert from 'node:assert/strict';
import { createAttractors, addAttractor, removeAttractor, falloffMagnitude, sourceForce, fieldAt, applyAttractors, circularOrbitSpeed, escapeSpeed, attractorRings, attractorsToJSON, attractorsFromJSON } from '../src/attractors.js';
import { createBody, addShape, DYNAMIC, STATIC } from '../src/body.js';
import { box } from '../src/shapes.js';

const near = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} vs ${b}`);
const mk = (type = DYNAMIC, position = { x: 0, y: 0 }) => { const b = createBody({ type, position }); addShape(b, box(0.5, 0.5)); return b; };

test('falloff modes and softening', () => {
  const set = createAttractors();
  const id = addAttractor(set, { x: 0, y: 0, strength: 8, falloff: 'inverse2' });
  const s = set.sources[0];
  near(falloffMagnitude(s, 2), 2);
  near(falloffMagnitude(s, 0.01), 8 / 0.0625); // softened at 0.25
  const lin = { strength: 10, radius: 5, softening: 0.25, falloff: 'linear' };
  near(falloffMagnitude(lin, 2.5), 5);
  assert.equal(falloffMagnitude(lin, 6), 0);
  assert.ok(removeAttractor(set, id) && !removeAttractor(set, id));
  assert.throws(() => addAttractor(set, { x: 0, y: 0, falloff: 'x' }), TypeError);
  assert.throws(() => addAttractor(set, { x: 0, y: 0, radius: 0 }), RangeError);
});

test('attracts toward and repels away, scaled by mass', () => {
  const set = createAttractors();
  addAttractor(set, { x: 10, y: 0, strength: 4, falloff: 'constant' });
  const f = sourceForce(set.sources[0], { x: 0, y: 0 }, 3);
  near(f.x, 12); near(f.y, 0);
  addAttractor(set, { x: 0, y: 5, strength: -2, falloff: 'constant', byMass: false });
  const g = fieldAt(set, { x: 0, y: 0 }, 1);
  near(g.x, 4); near(g.y, -2); // repulsor above pushes the body down
});

test('applyAttractors only moves dynamic bodies', () => {
  const set = createAttractors();
  addAttractor(set, { x: 0, y: 10, strength: 5, falloff: 'constant' });
  const d = mk(), s = mk(STATIC), ig = mk(); ig.ignoreAttractors = true;
  assert.equal(applyAttractors([d, s, ig], set), 1);
  assert.ok(d.force.y > 0);
  assert.equal(s.force.y, 0);
  assert.equal(ig.force.y, 0);
});

test('orbit/escape speeds, rings and JSON', () => {
  const set = createAttractors();
  addAttractor(set, { x: 0, y: 0, strength: 100 });
  addAttractor(set, { x: 3, y: 3, strength: -1, radius: 2, falloff: 'linear' });
  near(circularOrbitSpeed(set.sources[0], 10), Math.sqrt(10));
  near(escapeSpeed(set.sources[0], 50), 2);
  const rings = attractorRings(set, 8);
  assert.equal(rings.length, 1);
  assert.ok(rings[0].repel);
  assert.equal(rings[0].points.length, 8);
  const back = attractorsFromJSON(JSON.parse(JSON.stringify(attractorsToJSON(set))));
  assert.equal(back.sources.length, 2);
  assert.equal(back.sources[0].radius, Infinity);
  assert.equal(back.sources[1].radius, 2);
});
