// World: owns bodies, gravity and stable ids; steps the simulation.
import { step as integrate } from './integrator.js';

/** Create a world. opts: { gravity } */
export function createWorld(opts = {}) {
  return {
    gravity: { ...(opts.gravity ?? { x: 0, y: -9.81 }) },
    bodies: [],
    byId: new Map(),
    nextId: 1,
    time: 0,
    stepCount: 0,
  };
}

/** Add a body; assigns a stable, never-reused id. Throws if already in a world. */
export function addBody(world, body) {
  if (body.id !== -1) throw new Error(`body already in a world (id ${body.id})`);
  body.id = world.nextId++;
  world.bodies.push(body);
  world.byId.set(body.id, body);
  return body;
}

/** Remove a body by object or id. Returns true if something was removed. */
export function removeBody(world, bodyOrId) {
  const id = typeof bodyOrId === 'number' ? bodyOrId : bodyOrId.id;
  const b = world.byId.get(id);
  if (!b) return false;
  world.byId.delete(id);
  world.bodies.splice(world.bodies.indexOf(b), 1);
  b.id = -1;
  return true;
}

export const getBody = (world, id) => world.byId.get(id) ?? null;

/** Set gravity vector. */
export function setGravity(world, x, y) { world.gravity.x = x; world.gravity.y = y; }

/** Advance every body by dt using the integrator. */
export function stepWorld(world, dt) {
  if (!(dt > 0)) throw new RangeError('dt must be positive');
  for (const b of world.bodies) integrate(b, dt, world.gravity);
  world.time += dt;
  world.stepCount++;
  return world;
}

/** Iterate bodies of one type. */
export function* bodiesOfType(world, type) {
  for (const b of world.bodies) if (b.type === type) yield b;
}
