// Particle emitter with simple collisions: spawns short-lived circles, bounces them off a floor, walls and static circles.
import { mulberry32 } from './rng.js';

/** Create an emitter. opts: { x, y, angle, spread, speed, speedJitter, rate, life, radius, gravity, restitution, max, seed } */
export function createEmitter(opts = {}) {
  const { x = 0, y = 0, angle = Math.PI / 2, spread = 0.5, speed = 4, speedJitter = 0.3, rate = 30, life = 2, radius = 0.05, gravity = -9.8, restitution = 0.5, max = 500, seed = 1 } = opts;
  if (rate < 0 || life <= 0 || radius <= 0 || max < 1) throw new RangeError('invalid emitter options');
  return { x, y, angle, spread, speed, speedJitter, rate, life, radius, gravity, restitution, max, rng: mulberry32(seed), acc: 0, particles: [], spawned: 0, bounces: 0, colliders: { floorY: null, walls: null, circles: [] } };
}

/** Set collision geometry: { floorY, walls: [xMin, xMax], circles: [{x,y,r}] }. */
export function setColliders(em, c) {
  em.colliders = { floorY: c.floorY ?? null, walls: c.walls ?? null, circles: c.circles ?? [] };
}

function spawn(em) {
  const a = em.angle + (em.rng() - 0.5) * em.spread;
  const s = em.speed * (1 + (em.rng() - 0.5) * 2 * em.speedJitter);
  em.particles.push({ x: em.x, y: em.y, vx: Math.cos(a) * s, vy: Math.sin(a) * s, age: 0 });
  em.spawned++;
}

/** Advance the emitter by dt: spawn, integrate, collide, and cull dead particles. */
export function stepEmitter(em, dt) {
  em.acc += em.rate * dt;
  while (em.acc >= 1) {
    em.acc -= 1;
    if (em.particles.length < em.max) spawn(em);
  }
  const { floorY, walls, circles } = em.colliders;
  const r = em.radius, e = em.restitution;
  for (const p of em.particles) {
    p.vy += em.gravity * dt;
    p.x += p.vx * dt;
    p.y += p.vy * dt;
    p.age += dt;
    if (floorY !== null && p.y - r < floorY) { p.y = floorY + r; if (p.vy < 0) { p.vy = -p.vy * e; em.bounces++; } }
    if (walls) {
      if (p.x - r < walls[0]) { p.x = walls[0] + r; if (p.vx < 0) { p.vx = -p.vx * e; em.bounces++; } }
      if (p.x + r > walls[1]) { p.x = walls[1] - r; if (p.vx > 0) { p.vx = -p.vx * e; em.bounces++; } }
    }
    for (const c of circles) {
      const dx = p.x - c.x, dy = p.y - c.y, d = Math.hypot(dx, dy), min = c.r + r;
      if (d < min && d > 1e-9) {
        const nx = dx / d, ny = dy / d;
        p.x = c.x + nx * min; p.y = c.y + ny * min;
        const vn = p.vx * nx + p.vy * ny;
        if (vn < 0) { p.vx -= (1 + e) * vn * nx; p.vy -= (1 + e) * vn * ny; em.bounces++; }
      }
    }
  }
  em.particles = em.particles.filter((p) => p.age < em.life);
}

/** Fade factor 1 -> 0 over a particle's life, for alpha. */
export const particleAlpha = (em, p) => Math.max(0, 1 - p.age / em.life);
/** Count of living particles. */
export const aliveCount = (em) => em.particles.length;
