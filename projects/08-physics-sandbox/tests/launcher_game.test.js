import test from 'node:test';
import assert from 'node:assert/strict';
import { createWorld } from '../src/world.js';
import {
  clampPull, launchVelocity, predictPath, createLauncherGame, fire, targetStatus, updateScore, settleShot, stars,
} from '../src/launcher_game.js';

test('clampPull limits the stretch and keeps direction', () => {
  const p = clampPull({ x: 0, y: 0 }, { x: -30, y: 0 }, 3);
  assert.equal(p.length, 3);
  assert.ok(Math.abs(p.x + 3) < 1e-9 && p.y === 0);
  assert.equal(clampPull({ x: 0, y: 0 }, { x: -1, y: 1 }, 3).length, Math.SQRT2);
});

test('launchVelocity points opposite to the pull and scales with it', () => {
  const v = launchVelocity({ x: -2, y: -1 }, 5);
  assert.deepEqual(v, { x: 10, y: 5 });
});

test('predictPath follows a parabola', () => {
  const pts = predictPath({ x: 0, y: 0 }, { x: 10, y: 10 }, -10, 1, 2);
  assert.deepEqual(pts[0], { x: 10, y: 5 });
  assert.deepEqual(pts[1], { x: 20, y: 0 });
});

test('createLauncherGame builds a 3-row pyramid of 6 targets', () => {
  const g = createLauncherGame(createWorld());
  assert.equal(g.targets.length, 6);
  assert.equal(g.state, 'aiming');
  assert.equal(g.shotsLeft, 3);
});

test('fire spawns a ball, spends a shot, and refuses a second fire while flying', () => {
  const g = createLauncherGame(createWorld());
  assert.equal(fire(g, { x: g.anchor.x, y: g.anchor.y }), null); // no pull
  const ball = fire(g, { x: g.anchor.x - 2, y: g.anchor.y - 1 });
  assert.ok(ball && ball.v.x > 0 && ball.v.y > 0);
  assert.equal(g.shotsLeft, 2);
  assert.equal(fire(g, { x: g.anchor.x - 2, y: g.anchor.y }), null);
});

test('updateScore counts each moved or toppled target once', () => {
  const g = createLauncherGame(createWorld());
  assert.equal(updateScore(g), 0);
  g.targets[0].body.xf.p.x += 2;
  assert.equal(targetStatus(g.targets[0]), 'moved');
  g.targets[1].body.xf.angle = 1.2;
  assert.equal(updateScore(g), 40 + 100);
  assert.equal(updateScore(g), 0);
});

test('settleShot ends the game as won with a bonus, or lost when out of shots', () => {
  const g = createLauncherGame(createWorld());
  fire(g, { x: g.anchor.x - 2, y: g.anchor.y });
  for (const t of g.targets) t.scored = 'toppled';
  g.ball.xf.p.x = 99;
  assert.ok(settleShot(g));
  assert.equal(g.state, 'won');
  assert.equal(g.score, 2 * 150);
  assert.equal(g.world.bodies.includes(g.ball), false);

  const h = createLauncherGame(createWorld(), { shots: 1 });
  fire(h, { x: h.anchor.x - 2, y: h.anchor.y });
  h.ball.xf.p.y = -10;
  settleShot(h);
  assert.equal(h.state, 'lost');
});

test('stars rate one-shot clears highest', () => {
  const g = createLauncherGame(createWorld());
  g.shotsFired = 1;
  for (const t of g.targets) t.scored = 'moved';
  assert.equal(stars(g), 3);
  g.shotsFired = 3;
  assert.equal(stars(g), 1);
  g.targets.forEach((t, i) => { t.scored = i < 2 ? 'moved' : false; });
  assert.equal(stars(g), 0);
});
