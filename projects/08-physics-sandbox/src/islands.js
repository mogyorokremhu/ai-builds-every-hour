// Islands 6.1: contact graph + union-find. Bodies that touch (through dynamic bodies) form an island
// that can be solved, and later put to sleep, independently of every other island.
import { STATIC, KINEMATIC } from './body.js';

/** Disjoint-set forest with path halving and union by size. */
export class UnionFind {
  constructor(n) {
    this.parent = Int32Array.from({ length: n }, (_, i) => i);
    this.size = new Int32Array(n).fill(1);
    this.count = n;
  }
  find(i) {
    const p = this.parent;
    while (p[i] !== i) { p[i] = p[p[i]]; i = p[i]; }
    return i;
  }
  union(a, b) {
    let ra = this.find(a), rb = this.find(b);
    if (ra === rb) return false;
    if (this.size[ra] < this.size[rb]) [ra, rb] = [rb, ra];
    this.parent[rb] = ra;
    this.size[ra] += this.size[rb];
    this.count--;
    return true;
  }
  connected(a, b) { return this.find(a) === this.find(b); }
}

const isDynamic = (b) => b.type !== STATIC && b.type !== KINEMATIC;

/**
 * Build islands from bodies and constraints (contacts or joints with bodyA/bodyB).
 * Static and kinematic bodies never merge islands: a contact with one only attaches to the dynamic side.
 * Constraints between two non-dynamic bodies are ignored. Islands are ordered by their first body.
 * @returns {Array<{bodies:Array, contacts:Array}>} bodies = dynamic bodies only
 */
export function buildIslands(bodies, contacts) {
  const index = new Map();
  bodies.forEach((b, i) => index.set(b, i));
  const uf = new UnionFind(bodies.length);
  const live = [];
  for (const c of contacts) {
    const ia = index.get(c.bodyA), ib = index.get(c.bodyB);
    if (ia === undefined || ib === undefined) continue;
    const da = isDynamic(c.bodyA), db = isDynamic(c.bodyB);
    if (!da && !db) continue;
    if (da && db) uf.union(ia, ib);
    live.push(c);
  }
  const byRoot = new Map();
  const get = (root) => {
    let isl = byRoot.get(root);
    if (!isl) byRoot.set(root, (isl = { bodies: [], contacts: [] }));
    return isl;
  };
  bodies.forEach((b, i) => { if (isDynamic(b)) get(uf.find(i)).bodies.push(b); });
  for (const c of live) {
    const dyn = isDynamic(c.bodyA) ? c.bodyA : c.bodyB;
    get(uf.find(index.get(dyn))).contacts.push(c);
  }
  return [...byRoot.values()];
}
