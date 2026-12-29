// Interaction 9.3: spawn tool. Click to drop a shape at the pointer: circle, box, wide or tall
// plank, with optional seeded size jitter / random rotation and a cap that recycles the oldest body.
import { createBody } from './body.js';
import { circle, box } from './shapes.js';
import { addBody, removeBody } from './world.js';
import { screenToWorldPoint } from './picking.js';

export const SPAWN_KINDS = ['circle', 'box', 'wide', 'tall'];

/** Build the shape for a spawn kind at a given size (radius / half-extent). */
export function makeSpawnShape(kind, size) {
  switch (kind) {
    case 'circle': return circle(size);
    case 'box': return box(size, size);
    case 'wide': return box(size * 1.8, size * 0.6);
    case 'tall': return box(size * 0.6, size * 1.8);
    default: throw new TypeError(`unknown spawn kind ${kind}`);
  }
}

export class SpawnTool {
  /**
   * opts: { kind, size, jitter (0..1 relative size variation), randomAngle, maxBodies,
   *         density, restitution-free: material left to world defaults, rng: () => [0,1) }
   */
  constructor(opts = {}) {
    this.kind = opts.kind ?? 'circle';
    this.size = opts.size ?? 0.5;
    this.jitter = opts.jitter ?? 0;
    this.randomAngle = opts.randomAngle ?? false;
    this.maxBodies = opts.maxBodies ?? 500;
    this.density = opts.density ?? 1;
    this.rng = opts.rng ?? Math.random;
    this.spawned = [];
  }

  setKind(kind) {
    if (!SPAWN_KINDS.includes(kind)) throw new TypeError(`unknown spawn kind ${kind}`);
    this.kind = kind;
  }

  /** Cycle to the next kind (bound to a key later). Returns the new kind. */
  nextKind() {
    this.kind = SPAWN_KINDS[(SPAWN_KINDS.indexOf(this.kind) + 1) % SPAWN_KINDS.length];
    return this.kind;
  }

  /** Spawn at a world point. Oldest spawned body is removed when maxBodies is exceeded. */
  spawnAt(world, x, y) {
    const size = this.size * (1 + this.jitter * (this.rng() * 2 - 1));
    const body = createBody({
      position: { x, y },
      angle: this.randomAngle ? this.rng() * Math.PI * 2 : 0,
      shapes: [makeSpawnShape(this.kind, Math.max(size, 0.05))],
      density: this.density,
    });
    addBody(world, body);
    this.spawned.push(body);
    while (this.spawned.length > this.maxBodies) removeBody(world, this.spawned.shift());
    return body;
  }

  /** Spawn at a screen position through the camera. */
  spawnAtScreen(world, camera, sx, sy) {
    const p = screenToWorldPoint(camera, sx, sy);
    return this.spawnAt(world, p.x, p.y);
  }

  /** Forget bodies (e.g. after a scene reset) without touching the world. */
  clear() { this.spawned.length = 0; }
}
