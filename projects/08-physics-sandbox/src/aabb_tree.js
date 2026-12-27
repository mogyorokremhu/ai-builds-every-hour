// Dynamic AABB tree (Box2D-style): leaves hold fattened boxes, internal nodes hold unions.
// Insertion picks the cheapest sibling by surface-area heuristic; AVL-style rotations keep it balanced.
import { aabb, union, overlaps, perimeter, containsBox, fatten } from './aabb.js';

const NULL = -1;

/** Create an empty tree. `margin` is the fattening applied to leaf boxes. */
export function createTree(margin = 0.1) {
  return { root: NULL, nodes: [], free: [], margin, leafCount: 0 };
}

function allocNode(t) {
  const n = { box: aabb(), parent: NULL, left: NULL, right: NULL, height: 0, data: null };
  if (t.free.length) { const i = t.free.pop(); t.nodes[i] = n; return i; }
  t.nodes.push(n);
  return t.nodes.length - 1;
}
const freeNode = (t, i) => { t.nodes[i] = null; t.free.push(i); };
const isLeaf = (t, i) => t.nodes[i].left === NULL;

function findBestSibling(t, box) {
  let i = t.root;
  while (!isLeaf(t, i)) {
    const n = t.nodes[i], l = t.nodes[n.left], r = t.nodes[n.right];
    const area = perimeter(n.box);
    const combined = perimeter(union(n.box, box));
    const cost = 2 * combined, inherit = 2 * (combined - area);
    const costOf = (c) => isLeafNode(c)
      ? perimeter(union(box, c.box)) + inherit
      : perimeter(union(box, c.box)) - perimeter(c.box) + inherit;
    const cl = costOf(l), cr = costOf(r);
    if (cost < cl && cost < cr) break;
    i = cl < cr ? n.left : n.right;
  }
  return i;
}
const isLeafNode = (n) => n.left === NULL;

function rotateOnce(t, a) {
  const A = t.nodes[a];
  if (A.height < 2) return a;
  const b = A.left, c = A.right, B = t.nodes[b], C = t.nodes[c];
  const balance = C.height - B.height;
  if (balance > 1) return rotateUp(t, a, c, b, 'right');
  if (balance < -1) return rotateUp(t, a, b, c, 'left');
  return a;
}

// Lift `up` (a child of `a`) above `a`; `a` keeps `stay` and takes the shorter grandchild of `up`.
function rotateUp(t, a, up, stay, side) {
  const A = t.nodes[a], U = t.nodes[up];
  const f = U.left, g = U.right;
  U.left = a; U.parent = A.parent; A.parent = up;
  if (U.parent !== NULL) {
    const P = t.nodes[U.parent];
    if (P.left === a) P.left = up; else P.right = up;
  } else t.root = up;
  const [tall, short] = t.nodes[f].height > t.nodes[g].height ? [f, g] : [g, f];
  U.right = tall;
  if (side === 'right') A.right = short; else A.left = short;
  t.nodes[short].parent = a;
  t.nodes[tall].parent = up;
  A.box = union(t.nodes[A.left].box, t.nodes[A.right].box);
  U.box = union(A.box, t.nodes[tall].box);
  A.height = 1 + Math.max(t.nodes[A.left].height, t.nodes[A.right].height);
  U.height = 1 + Math.max(A.height, t.nodes[tall].height);
  return up;
}

function refit(t, start) {
  let i = start;
  while (i !== NULL) {
    i = rotateOnce(t, i);
    const n = t.nodes[i], l = t.nodes[n.left], r = t.nodes[n.right];
    n.height = 1 + Math.max(l.height, r.height);
    n.box = union(l.box, r.box);
    i = n.parent;
  }
}

function insertLeaf(t, leaf) {
  t.leafCount++;
  if (t.root === NULL) { t.root = leaf; t.nodes[leaf].parent = NULL; return; }
  const box = t.nodes[leaf].box;
  const sib = findBestSibling(t, box);
  const oldParent = t.nodes[sib].parent;
  const np = allocNode(t), P = t.nodes[np];
  P.parent = oldParent; P.box = union(box, t.nodes[sib].box); P.height = t.nodes[sib].height + 1;
  P.left = sib; P.right = leaf;
  t.nodes[sib].parent = np; t.nodes[leaf].parent = np;
  if (oldParent === NULL) t.root = np;
  else if (t.nodes[oldParent].left === sib) t.nodes[oldParent].left = np;
  else t.nodes[oldParent].right = np;
  refit(t, np);
}

function removeLeaf(t, leaf) {
  t.leafCount--;
  if (leaf === t.root) { t.root = NULL; return; }
  const p = t.nodes[leaf].parent, P = t.nodes[p], g = P.parent;
  const sib = P.left === leaf ? P.right : P.left;
  if (g !== NULL) {
    const G = t.nodes[g];
    if (G.left === p) G.left = sib; else G.right = sib;
    t.nodes[sib].parent = g;
    freeNode(t, p);
    refit(t, g);
  } else {
    t.root = sib; t.nodes[sib].parent = NULL; freeNode(t, p);
  }
}

/** Insert a tight box with user data; returns a proxy id (stable until removed). */
export function createProxy(t, box, data = null) {
  const id = allocNode(t);
  t.nodes[id].box = fatten(box, t.margin);
  t.nodes[id].data = data;
  insertLeaf(t, id);
  return id;
}

/** Remove a proxy. */
export function destroyProxy(t, id) {
  removeLeaf(t, id);
  freeNode(t, id);
}

/** Update a proxy's tight box. Returns true if the leaf had to be re-inserted. */
export function moveProxy(t, id, box, displacement = { x: 0, y: 0 }) {
  if (containsBox(t.nodes[id].box, box)) return false;
  removeLeaf(t, id);
  let b = fatten(box, t.margin);
  const dx = displacement.x * 2, dy = displacement.y * 2;
  b = aabb(b.min.x + Math.min(dx, 0), b.min.y + Math.min(dy, 0), b.max.x + Math.max(dx, 0), b.max.y + Math.max(dy, 0));
  t.nodes[id].box = b;
  insertLeaf(t, id);
  return true;
}

/** Call cb(id, data) for every leaf whose fat box overlaps `box`. Return false from cb to stop. */
export function query(t, box, cb) {
  if (t.root === NULL) return;
  const stack = [t.root];
  while (stack.length) {
    const i = stack.pop(), n = t.nodes[i];
    if (!overlaps(n.box, box)) continue;
    if (n.left === NULL) { if (cb(i, n.data) === false) return; }
    else stack.push(n.left, n.right);
  }
}

/** Height of the tree (0 for a single leaf, -1 when empty). */
export const treeHeight = (t) => (t.root === NULL ? -1 : t.nodes[t.root].height);

/** Sum of internal node perimeters: lower means a tighter tree. */
export function treeCost(t) {
  let c = 0;
  for (const n of t.nodes) if (n && n.left !== NULL) c += perimeter(n.box);
  return c;
}

/** Throw if any structural invariant is broken (parent links, heights, enclosing boxes). */
export function validate(t) {
  if (t.root === NULL) return true;
  let leaves = 0;
  const walk = (i, parent) => {
    const n = t.nodes[i];
    if (n.parent !== parent) throw new Error(`bad parent at ${i}`);
    if (n.left === NULL) { leaves++; if (n.height !== 0) throw new Error('leaf height'); return 0; }
    const hl = walk(n.left, i), hr = walk(n.right, i);
    if (n.height !== 1 + Math.max(hl, hr)) throw new Error(`bad height at ${i}`);
    if (!containsBox(n.box, t.nodes[n.left].box) || !containsBox(n.box, t.nodes[n.right].box)) throw new Error(`box at ${i}`);
    return n.height;
  };
  walk(t.root, NULL);
  if (leaves !== t.leafCount) throw new Error('leaf count');
  return true;
}
