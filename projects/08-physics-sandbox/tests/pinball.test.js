import test from 'node:test';
import assert from 'node:assert/strict';
import { createWorld, stepWorld } from '../src/world.js';
import {
  createPinball, setFlipper, flipperAngle, driveFlippers, plunge, applyBumpers, checkDrain, tick, tableGravity,
} from '../src/pinball.js';

const mk = () => createPinball(createWorld());

test('tableGravity is weaker than full gravity and points down', () => {
  const g = tableGravity();
  assert.ok(g.y < 0 && Math.abs(g.y) < 9.81 * 4);
});

test('createPinball builds walls, 3 bumpers and 2 flippers', () => {
  const g = mk();
  assert.equal(g.bumpers.length, 3);
  assert.equal(g.flippers.length, 2);
  assert.equal(g.state, 'ready');
  assert.equal(g.world.gravity.y, tableGravity().y);
});

test('flipper swings up to its target and stops there', () => {
  const g = mk();
  const f = g.flippers[0];
  setFlipper(g, -1, true);
  for (let i = 0; i < 60; i++) { driveFlippers(g, 1 / 60); stepWorld(g.world, 1 / 60); }
  assert.ok(Math.abs(flipperAngle(f) - g.cfg.flipperUp) < 1e-6);
  setFlipper(g, -1, false);
  for (let i = 0; i < 60; i++) { driveFlippers(g, 1 / 60); stepWorld(g.world, 1 / 60); }
  assert.ok(Math.abs(flipperAngle(f) - g.cfg.flipperRest) < 1e-6);
});

test('plunge launches once per ball and only when ready', () => {
  const g = mk();
  const b = plunge(g, 1);
  assert.ok(b && b.v.y > 0);
  assert.equal(g.ballsLeft, 2);
  assert.equal(plunge(g, 1), null);
});

test('bumper kicks the ball away and scores, then cools down', () => {
  const g = mk();
  plunge(g, 1);
  const bp = g.bumpers[0];
  g.ball.xf.p.x = bp.body.xf.p.x + 0.6; g.ball.xf.p.y = bp.body.xf.p.y;
  g.ball.v.x = 0; g.ball.v.y = 0;
  assert.equal(applyBumpers(g, 1 / 60), 100);
  assert.ok(g.ball.v.x > 5);
  assert.equal(g.score, 100);
  assert.equal(applyBumpers(g, 1 / 60), 0); // cooldown
});

test('draining ends the turn, and the last ball ends the game', () => {
  const g = mk();
  plunge(g); g.ball.xf.p.y = -2;
  assert.equal(checkDrain(g), true);
  assert.equal(g.state, 'ready');
  plunge(g); g.ball.xf.p.y = -2; checkDrain(g);
  plunge(g); g.ball.xf.p.y = -2; checkDrain(g);
  assert.equal(g.state, 'over');
  assert.equal(plunge(g), null);
});

test('tick runs a whole ball until it drains without errors', () => {
  const g = mk();
  plunge(g, 0.3);
  let n = 0;
  while (g.state === 'playing' && n++ < 3000) tick(g, 1 / 60, stepWorld);
  assert.notEqual(g.state, 'playing');
});
