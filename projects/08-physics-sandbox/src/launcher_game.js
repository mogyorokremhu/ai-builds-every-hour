// Phase 19.1: launcher game (slingshot knock-down). Pure game logic on top of the world/body API:
// a slingshot anchor, drag-to-aim (pull back, release forward), a tower of target blocks, and scoring
// for every block that was knocked over or pushed off its starting spot. Stepping is left to the caller,
// so the same logic runs in the browser loop and in deterministic tests.
import { addBody, removeBody } from './world.js';
import { createBody, DYNAMIC, STATIC } from './body.js';
import { box, circle } from './shapes.js';

export const LAUNCHER_DEFAULTS = Object.freeze({
  maxPull: 3,        // metres the band can be stretched
  powerPerMetre: 7,  // launch speed (m/s) per metre of pull
  shots: 3,
  ballRadius: 0.3,
  knockAngle: 0.6,   // rad a block must tilt to count as toppled
  moveDistance: 0.75, // metres a block must travel to count as displaced
  pointsTopple: 100,
  pointsMove: 40,
  shotBonus: 150,    // per unused shot when every target is down
});

/** Clamp a pull vector (from the anchor to the dragged ball) to maxPull. */
export function clampPull(anchor, pointer, maxPull = LAUNCHER_DEFAULTS.maxPull) {
  const dx = pointer.x - anchor.x, dy = pointer.y - anchor.y;
  const len = Math.hypot(dx, dy);
  if (len <= maxPull || len === 0) return { x: dx, y: dy, length: len };
  const k = maxPull / len;
  return { x: dx * k, y: dy * k, length: maxPull };
}

/** Launch velocity for a pull: opposite to the pull direction, proportional to its length. */
export function launchVelocity(pull, powerPerMetre = LAUNCHER_DEFAULTS.powerPerMetre) {
  return { x: -pull.x * powerPerMetre, y: -pull.y * powerPerMetre };
}

/** Sample the predicted flight path (no drag, ignores collisions) for an aiming guide. */
export function predictPath(start, v, gravityY = -9.81, dt = 0.1, count = 12) {
  const pts = [];
  for (let i = 1; i <= count; i++) {
    const t = i * dt;
    pts.push({ x: start.x + v.x * t, y: start.y + v.y * t + 0.5 * gravityY * t * t });
  }
  return pts;
}

/** Build the game: static ground + anchor post, a pyramid of block targets. Returns the game state. */
export function createLauncherGame(world, opts = {}) {
  const cfg = { ...LAUNCHER_DEFAULTS, ...opts };
  const anchor = { x: opts.anchorX ?? -6, y: opts.anchorY ?? 2 };
  const groundY = opts.groundY ?? 0;
  const ground = addBody(world, createBody({ type: STATIC, position: { x: 0, y: groundY - 0.5 }, shapes: [box(20, 0.5)] }));
  addBody(world, createBody({ type: STATIC, position: { x: anchor.x, y: groundY + anchor.y / 2 }, shapes: [box(0.15, anchor.y / 2)] }));
  const targets = [];
  const rows = opts.rows ?? 3, bw = 0.4, bh = 0.4, left = opts.towerX ?? 4;
  for (let r = 0; r < rows; r++) {
    for (let c = 0; c < rows - r; c++) {
      const pos = { x: left + (c + r * 0.5) * (bw * 2 + 0.02), y: groundY + bh + r * (bh * 2 + 0.01) };
      const b = addBody(world, createBody({ type: DYNAMIC, position: pos, shapes: [box(bw, bh)], density: 1 }));
      targets.push({ body: b, home: { ...pos }, scored: false });
    }
  }
  return { world, cfg, anchor, ground, targets, ball: null, shotsLeft: cfg.shots, score: 0, shotsFired: 0, state: 'aiming', log: [] };
}

/** Fire a ball from the anchor with the given pointer position. Returns the ball body, or null if not allowed. */
export function fire(game, pointer) {
  if (game.state !== 'aiming' || game.shotsLeft <= 0) return null;
  const pull = clampPull(game.anchor, pointer, game.cfg.maxPull);
  if (pull.length < 0.2) return null; // too weak to count as a shot
  const v = launchVelocity(pull, game.cfg.powerPerMetre);
  game.ball = addBody(game.world, createBody({
    type: DYNAMIC, position: { x: game.anchor.x + pull.x, y: game.anchor.y + pull.y },
    linearVelocity: v, shapes: [circle(game.cfg.ballRadius)], density: 3,
  }));
  game.shotsLeft--; game.shotsFired++; game.state = 'flying';
  return game.ball;
}

/** Has a target been knocked over (tilted) or displaced far enough from its home? */
export function targetStatus(t, cfg = LAUNCHER_DEFAULTS) {
  const p = t.body.xf.p;
  const ang = Math.abs(Math.atan2(Math.sin(t.body.xf.angle ?? 0), Math.cos(t.body.xf.angle ?? 0)));
  const dist = Math.hypot(p.x - t.home.x, p.y - t.home.y);
  if (ang >= cfg.knockAngle || p.y < t.home.y - 0.8) return 'toppled';
  if (dist >= cfg.moveDistance) return 'moved';
  return 'standing';
}

/** Re-score targets after stepping. Each target scores once. Returns points gained this call. */
export function updateScore(game) {
  let gained = 0;
  for (const t of game.targets) {
    if (t.scored) continue;
    const s = targetStatus(t, game.cfg);
    if (s === 'standing') continue;
    t.scored = s;
    gained += s === 'toppled' ? game.cfg.pointsTopple : game.cfg.pointsMove;
    game.log.push(`${s} +${s === 'toppled' ? game.cfg.pointsTopple : game.cfg.pointsMove}`);
  }
  game.score += gained;
  return gained;
}

/** Is the ball finished (out of bounds, or slow and resting)? Removes it and advances the state. */
export function settleShot(game, { bounds = 25, restSpeed = 0.15 } = {}) {
  if (game.state !== 'flying' || !game.ball) return false;
  const b = game.ball, p = b.xf.p;
  const out = Math.abs(p.x) > bounds || p.y < -5;
  const rest = Math.hypot(b.v.x, b.v.y) < restSpeed && p.y < game.ground.xf.p.y + 1.5;
  if (!out && !rest) return false;
  removeBody(game.world, b);
  game.ball = null;
  const allDown = game.targets.every((t) => t.scored);
  if (allDown) {
    game.score += game.shotsLeft * game.cfg.shotBonus;
    game.state = 'won';
  } else game.state = game.shotsLeft > 0 ? 'aiming' : 'lost';
  return true;
}

/** Star rating 0-3 from the fraction of targets down and shots used. */
export function stars(game) {
  const down = game.targets.filter((t) => t.scored).length / game.targets.length;
  if (down >= 1) return game.shotsFired <= 1 ? 3 : game.shotsFired <= 2 ? 2 : 1;
  return down >= 0.5 ? 1 : 0;
}
