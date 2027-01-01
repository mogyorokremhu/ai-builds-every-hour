// Phase 19.2: pinball table. Pure game logic on top of the world/body API: slanted playfield with walls,
// static pop bumpers that kick the ball away and score, two kinematic flippers driven toward an up/down
// angle, a plunger launch, drain detection and a ball counter. Stepping is left to the caller.
import { addBody, removeBody } from './world.js';
import { createBody, DYNAMIC, STATIC, KINEMATIC } from './body.js';
import { box, circle } from './shapes.js';
import { angleOf } from './rot2.js';
import { approach } from './numeric.js';

export const PINBALL_DEFAULTS = Object.freeze({
  width: 6, height: 12,        // playfield size in metres (centred on x=0, bottom at y=0)
  tilt: 0.12,                  // playfield slope in rad; gravity is rotated accordingly
  ballRadius: 0.2,
  balls: 3,
  flipperLength: 1.1, flipperThickness: 0.12,
  flipperRest: -0.5, flipperUp: 0.5,  // rad, left flipper (mirrored for the right)
  flipperSpeed: 18,            // rad/s
  bumperRadius: 0.45, bumperKick: 6, bumperPoints: 100,
  plungerPower: 16,
  drainY: -1,
});

/** Gravity vector for a tilted playfield (the table is leant back, so only part of g pulls down). */
export function tableGravity(tilt = PINBALL_DEFAULTS.tilt, g = 9.81) {
  return { x: 0, y: -g * Math.sin(tilt) * 4 };
}

/** Build the table. Returns the game state. */
export function createPinball(world, opts = {}) {
  const cfg = { ...PINBALL_DEFAULTS, ...opts };
  const { width: w, height: h } = cfg;
  world.gravity.x = 0; world.gravity.y = tableGravity(cfg.tilt).y;
  const wall = (x, y, hx, hy) => addBody(world, createBody({ type: STATIC, position: { x, y }, shapes: [box(hx, hy)] }));
  wall(-w / 2 - 0.25, h / 2, 0.25, h / 2);
  wall(w / 2 + 0.25, h / 2, 0.25, h / 2);
  wall(0, h + 0.25, w / 2 + 0.5, 0.25);
  const bumpers = [[-1.3, 8.5], [1.3, 8.5], [0, 6.8]].map(([x, y]) => {
    const body = addBody(world, createBody({ type: STATIC, position: { x, y }, shapes: [circle(cfg.bumperRadius)] }));
    return { body, hits: 0, cooldown: 0 };
  });
  const mkFlipper = (side) => {
    const px = side * 1.05, py = 1.6, len = cfg.flipperLength;
    const rest = side < 0 ? cfg.flipperRest : Math.PI - cfg.flipperRest;
    const body = addBody(world, createBody({
      type: KINEMATIC, position: { x: px, y: py }, angle: rest,
      shapes: [box(len / 2, cfg.flipperThickness, { x: len / 2, y: 0 })],
    }));
    const up = side < 0 ? cfg.flipperUp : Math.PI - cfg.flipperUp;
    return { body, side, rest, up, target: rest, held: false };
  };
  const flippers = [mkFlipper(-1), mkFlipper(1)];
  return { world, cfg, bumpers, flippers, ball: null, ballsLeft: cfg.balls, score: 0, state: 'ready', plunged: 0 };
}

/** Hold or release a flipper by side (-1 left, +1 right). */
export function setFlipper(game, side, held) {
  const f = game.flippers.find((x) => x.side === side);
  if (!f) return false;
  f.held = !!held;
  f.target = held ? f.up : f.rest;
  return true;
}

/** Current flipper angle (radians, unwrapped into the [-pi, pi] range). */
export const flipperAngle = (f) => angleOf(f.body.xf.q);

/** Drive flippers toward their target angle by setting angular velocity; stops exactly on the target. */
export function driveFlippers(game, dt) {
  for (const f of game.flippers) {
    let diff = f.target - flipperAngle(f);
    diff = Math.atan2(Math.sin(diff), Math.cos(diff));
    const maxStep = game.cfg.flipperSpeed * dt;
    const step = approach(0, diff, maxStep);
    f.body.w = dt > 0 ? step / dt : 0;
  }
}

/** Launch a new ball up the right lane with the plunger. Returns the ball or null if not allowed. */
export function plunge(game, power = 1) {
  if (game.state !== 'ready' || game.ballsLeft <= 0) return null;
  const { width: w, ballRadius: r, plungerPower } = game.cfg;
  game.ball = addBody(game.world, createBody({
    type: DYNAMIC, position: { x: w / 2 - r - 0.05, y: 0.8 },
    linearVelocity: { x: -0.4 * power, y: plungerPower * Math.max(0.2, Math.min(1, power)) },
    shapes: [circle(r)], density: 2,
  }));
  game.ballsLeft--; game.plunged++; game.state = 'playing';
  return game.ball;
}

/** Kick the ball away from any bumper it touches (distance test, no contact events needed). */
export function applyBumpers(game, dt = 1 / 60) {
  const b = game.ball;
  if (!b || game.state !== 'playing') return 0;
  let gained = 0;
  for (const bp of game.bumpers) {
    bp.cooldown = Math.max(0, bp.cooldown - dt);
    const dx = b.xf.p.x - bp.body.xf.p.x, dy = b.xf.p.y - bp.body.xf.p.y;
    const d = Math.hypot(dx, dy);
    if (d <= game.cfg.bumperRadius + game.cfg.ballRadius + 0.03 && bp.cooldown === 0 && d > 0) {
      b.v.x = (dx / d) * game.cfg.bumperKick; b.v.y = (dy / d) * game.cfg.bumperKick;
      bp.hits++; bp.cooldown = 0.1; gained += game.cfg.bumperPoints;
    }
  }
  game.score += gained;
  return gained;
}

/** Has the ball fallen below the drain line? Removes it and ends the turn. */
export function checkDrain(game) {
  if (game.state !== 'playing' || !game.ball) return false;
  if (game.ball.xf.p.y > game.cfg.drainY) return false;
  removeBody(game.world, game.ball);
  game.ball = null;
  game.state = game.ballsLeft > 0 ? 'ready' : 'over';
  return true;
}

/** One frame: drive flippers, step the caller's world with `stepFn`, apply bumpers and drain. */
export function tick(game, dt, stepFn) {
  driveFlippers(game, dt);
  stepFn(game.world, dt);
  applyBumpers(game, dt);
  checkDrain(game);
  return game.state;
}
