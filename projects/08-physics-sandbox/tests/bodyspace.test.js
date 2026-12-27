import test from 'node:test';
import assert from 'node:assert/strict';
import * as S from '../src/bodyspace.js';
import { createBody } from '../src/body.js';
import { circle } from '../src/shapes.js';

const mk = () => createBody({ shapes: [circle(1)], position: { x: 2, y: 3 }, angle: Math.PI / 2 });
const close = (a, b) => assert.ok(Math.abs(a.x - b.x) < 1e-9 && Math.abs(a.y - b.y) < 1e-9, JSON.stringify([a, b]));

test('local to world point', () => close(S.getWorldPoint(mk(), { x: 1, y: 0 }), { x: 2, y: 4 }));
test('round trip point', () => { const b = mk(); close(S.getLocalPoint(b, S.getWorldPoint(b, { x: 0.3, y: -2 })), { x: 0.3, y: -2 }); });
test('vectors ignore translation', () => {
  const b = mk();
  close(S.getWorldVector(b, { x: 1, y: 0 }), { x: 0, y: 1 });
  close(S.getLocalVector(b, { x: 0, y: 1 }), { x: 1, y: 0 });
});
test('local point velocity includes spin', () => {
  const b = mk(); b.w = 2;
  close(S.localPointVelocity(b, { x: 1, y: 0 }), { x: -2, y: 0 });
});
