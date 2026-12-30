import test from 'node:test';
import assert from 'node:assert/strict';
import { createWater, addPool, inPool, submerged, buoyancy, waterDrag, applyWater, floatFraction, poolOf, waterToJSON, waterFromJSON, clipToPool } from '../src/water.js';
import { createBody, addShape, DYNAMIC, STATIC } from '../src/body.js';
import { box, circle } from '../src/shapes.js';

const near = (a, b, e = 1e-6) => assert.ok(Math.abs(a - b) < e, `${a} vs ${b}`);
const mk = (shape, position, density = 1) => { const b = createBody({ type: DYNAMIC, position }); addShape(b, shape, density); return b; };
const water = () => { const s = createWater(); addPool(s, { x: 0, y: 5, w: 20, h: 10 }); return s; }; // surface at y = 0

test('pool bounds and containment', () => {
  const s = water(); const p = s.pools[0];
  assert.ok(inPool(p, { x: 0, y: 1 }) && !inPool(p, { x: 0, y: -1 }) && !inPool(p, { x: 11, y: 5 }));
  assert.throws(() => addPool(s, { x: 0, y: 0, w: 0, h: 1 }), RangeError);
});

test('submerged area of a half-sunk box and a fully sunk circle', () => {
  const p = water().pools[0];
  const b = mk(box(1, 1), { x: 0, y: 0 }); // 2x2, half under
  const s = submerged(b, p);
  near(s.area, 2); near(s.y, 0.5);
  const c = mk(circle(1), { x: 0, y: 4 });
  near(submerged(c, p).area, Math.PI, 0.02);
  assert.equal(submerged(mk(box(1), { x: 0, y: -5 }), p).area, 0);
  assert.equal(clipToPool([{ x: 50, y: 0 }, { x: 51, y: 0 }, { x: 51, y: 1 }], p).length, 0);
});

test('buoyancy equals rho*g*area upward, at the submerged centroid', () => {
  const p = water().pools[0];
  const r = buoyancy(mk(box(1, 1), { x: 0, y: 0 }), p);
  near(r.force.y, -1000 * 9.81 * 2); near(r.fraction, 0.5); near(r.point.y, 0.5);
  assert.equal(buoyancy(mk(box(1), { x: 0, y: -9 }), p).point, null);
});

test('light body floats up, heavy body sinks', () => {
  const s = water();
  const wood = mk(box(0.5), { x: 0, y: 3 }, 500), steel = mk(box(0.5), { x: 5, y: 3 }, 7800);
  const net = (b) => { b.force = { x: 0, y: 0 }; applyWater([b], s); return b.force.y + b.mass * 9.81; };
  assert.ok(net(wood) < 0); assert.ok(net(steel) > 0);
  near(floatFraction(500), 0.5); near(floatFraction(2000), 1);
});

test('drag opposes relative motion and flow carries bodies', () => {
  const s = createWater(); addPool(s, { x: 0, y: 5, w: 20, h: 10, flow: { x: 2, y: 0 } });
  const d = waterDrag(s.pools[0], { x: 0, y: 0 }, 1);
  assert.ok(d.x > 0 && d.y === 0);
  const still = waterDrag(s.pools[0], { x: 2, y: 0 }, 1);
  near(still.x, 0);
  const st = createBody({ type: STATIC, position: { x: 0, y: 3 } }); addShape(st, box(1));
  assert.equal(applyWater([st], s), 0);
});

test('poolOf and JSON round trip', () => {
  const s = water();
  assert.equal(poolOf(s, mk(box(1), { x: 0, y: 3 })), s.pools[0]);
  assert.equal(poolOf(s, mk(box(1), { x: 0, y: -3 })), null);
  const s2 = waterFromJSON(waterToJSON(s));
  assert.deepEqual(s2.pools.map((p) => p.w), [20]);
});
