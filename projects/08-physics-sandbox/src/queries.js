// World queries 4.8: point and AABB overlap tests over every shape of every body.
// Results are lists of { body, shape, index } (index = shape position in body.shapes).
import { computeAABB, containsPoint } from './shapes.js';
import { overlaps, containsPoint as boxHasPoint } from './aabb.js';

function* eachShape(world) {
  for (const body of world.bodies) {
    const shapes = body.shapes ?? [];
    for (let index = 0; index < shapes.length; index++) yield { body, shape: shapes[index].shape, index };
  }
}

/** All shapes whose geometry contains world point p. opts.filter(body, shape) may reject candidates. */
export function queryPoint(world, p, opts = {}) {
  const out = [];
  for (const e of eachShape(world)) {
    if (opts.filter && !opts.filter(e.body, e.shape)) continue;
    const box = computeAABB(e.shape, e.body.xf);
    if (boxHasPoint(box, p) && containsPoint(e.shape, e.body.xf, p)) out.push(e);
  }
  return out;
}

/** All shapes whose fat-free AABB overlaps the query box (cheap broad query, like Box2D QueryAABB). */
export function queryAABB(world, box, opts = {}) {
  const out = [];
  for (const e of eachShape(world)) {
    if (opts.filter && !opts.filter(e.body, e.shape)) continue;
    if (overlaps(computeAABB(e.shape, e.body.xf), box)) out.push(e);
  }
  return out;
}

/** Topmost body under p (last added wins), or null. Handy for mouse picking. */
export function pickBody(world, p, opts = {}) {
  const hits = queryPoint(world, p, opts);
  return hits.length ? hits[hits.length - 1].body : null;
}

/** Unique bodies touched by a box query, in world order. */
export function bodiesInAABB(world, box, opts = {}) {
  const seen = new Set(), out = [];
  for (const e of queryAABB(world, box, opts)) if (!seen.has(e.body.id)) { seen.add(e.body.id); out.push(e.body); }
  return out;
}
