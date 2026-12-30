// Collision category/mask filters (Box2D-style). A shape/body carries { category, mask, group }:
//  - category: bit(s) saying what the thing IS (default 0x0001)
//  - mask:     bits of categories it is willing to collide WITH (default 0xFFFF)
//  - group:    non-zero equal groups always collide (positive) or never collide (negative)
// Two filters collide when group rule says so, else when each mask accepts the other's category.

export const DEFAULT_FILTER = Object.freeze({ category: 0x0001, mask: 0xffff, group: 0 });

/** Build a normalised filter; bits are coerced to unsigned 16-bit, group to a signed integer. */
export function makeFilter(o = {}) {
  const f = {
    category: (o.category ?? DEFAULT_FILTER.category) & 0xffff,
    mask: (o.mask ?? DEFAULT_FILTER.mask) & 0xffff,
    group: Math.trunc(o.group ?? 0),
  };
  if (!Number.isFinite(f.group)) throw new RangeError('group must be a finite integer');
  return f;
}

/** True if filters a and b let their owners collide. */
export function shouldCollide(a, b) {
  if (a.group !== 0 && a.group === b.group) return a.group > 0;
  return (a.mask & b.category) !== 0 && (b.mask & a.category) !== 0;
}

/** Named layers -> bits. createLayers(['player','enemy','wall']) gives player=1, enemy=2, wall=4. */
export function createLayers(names) {
  if (names.length > 16) throw new RangeError('at most 16 layers');
  const bits = {};
  names.forEach((n, i) => {
    if (n in bits) throw new Error(`duplicate layer ${n}`);
    bits[n] = 1 << i;
  });
  const all = (list) => list.reduce((m, n) => {
    if (!(n in bits)) throw new Error(`unknown layer ${n}`);
    return m | bits[n];
  }, 0);
  return {
    bits,
    /** filter({ is: 'player', hits: ['wall','enemy'] }); omit hits to hit everything. */
    filter: ({ is, hits, group = 0 }) => makeFilter({
      category: all([].concat(is)),
      mask: hits ? all(hits) : 0xffff,
      group,
    }),
    names: (bitsValue) => names.filter((n) => bitsValue & bits[n]),
  };
}

/** Body filter lives on body.filter; bodies without one use the default. */
export const filterOf = (body) => body.filter ?? DEFAULT_FILTER;
export const setBodyFilter = (body, o) => { body.filter = makeFilter(o); return body.filter; };
export const clearBodyFilter = (body) => { delete body.filter; };
export const bodiesCollide = (a, b) => shouldCollide(filterOf(a), filterOf(b));

/** Drop broadphase pairs ([idA, idB]) whose bodies must not collide. byId: Map or function id -> body. */
export function filterPairs(pairs, byId) {
  const get = typeof byId === 'function' ? byId : (id) => byId.get(id);
  return pairs.filter(([x, y]) => bodiesCollide(get(x), get(y)));
}

export const filterToJSON = (f) => ({ category: f.category, mask: f.mask, group: f.group });
export const filterFromJSON = (j) => makeFilter(j);
