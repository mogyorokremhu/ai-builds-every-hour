import test from 'node:test';
import assert from 'node:assert/strict';
import { snapValue, snapPoint, snapAngle, alignmentGuides, snapMove } from '../src/snap.js';

const B = (x0, y0, x1, y1) => ({ min: { x: x0, y: y0 }, max: { x: x1, y: y1 } });

test('snapValue rounds to grid and disables on 0', () => {
  assert.equal(snapValue(1.26, 0.5), 1.5);
  assert.equal(snapValue(-0.1, 0.5), 0);
  assert.equal(snapValue(3.3, 0), 3.3);
});

test('snapPoint snaps both axes', () => {
  assert.deepEqual(snapPoint({ x: 0.9, y: -1.4 }, 1), { x: 1, y: -1 });
});

test('snapAngle snaps to degrees', () => {
  assert.ok(Math.abs(snapAngle(0.8, 45) - Math.PI / 4) < 1e-12);
  assert.equal(snapAngle(0.8, 0), 0.8);
});

test('alignmentGuides aligns edges within threshold', () => {
  const r = alignmentGuides(B(0, 0, 1, 1), [B(2, 0.05, 3, 1.05)], 0.1);
  assert.ok(Math.abs(r.dy - 0.05) < 1e-12);
  assert.equal(r.dx, 0);
  assert.equal(r.guides.length, 1);
  assert.equal(r.guides[0].axis, 'y');
});

test('alignmentGuides can align centres', () => {
  const r = alignmentGuides(B(0, 0, 2, 2), [B(5, -1, 6, 3)], 0.1);
  assert.equal(r.dy, 0);
  assert.ok(r.guides.some((g) => g.axis === 'y' && g.value === 1));
});

test('no guides when too far', () => {
  const r = alignmentGuides(B(0, 0, 1, 1), [B(10, 10, 11, 11)], 0.1);
  assert.deepEqual(r, { dx: 0, dy: 0, guides: [] });
});

test('guide spans both bodies', () => {
  const r = alignmentGuides(B(0, 0, 1, 1), [B(0.02, 5, 1.02, 6)], 0.1);
  const g = r.guides.find((x) => x.axis === 'x');
  assert.equal(g.from, 0);
  assert.equal(g.to, 6);
});

test('snapMove prefers alignment, falls back to grid', () => {
  const near = snapMove(B(0.03, 0.4, 1.03, 1.4), [B(0, 5, 1, 6)], { grid: 0.5, threshold: 0.1 });
  assert.ok(Math.abs(near.dx + 0.03) < 1e-12);
  assert.ok(Math.abs(near.dy - 0.1) < 1e-12); // grid on y: 0.4 -> 0.5
  assert.equal(near.gridApplied.x, false);
  assert.equal(near.gridApplied.y, true);
});
