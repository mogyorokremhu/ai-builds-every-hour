// Broadphase tree visualisation (17.5): flatten an AABB tree into drawable rectangles by depth.
import { aabbRect } from './draw_debug.js';

export const TREE_STYLE = {
  leaf: '#e63946', palette: ['#264653', '#2a9d8f', '#e9c46a', '#f4a261', '#e76f51', '#6d597a'], lineWidth: 1,
};

/** Walk the tree (iteratively) and return [{ id, depth, leaf, box }] in pre-order. */
export function flattenTree(t) {
  const out = [];
  if (t.root < 0) return out;
  const stack = [[t.root, 0]];
  while (stack.length) {
    const [i, depth] = stack.pop();
    const n = t.nodes[i];
    const leaf = n.left < 0;
    out.push({ id: i, depth, leaf, box: n.box });
    if (!leaf) { stack.push([n.right, depth + 1]); stack.push([n.left, depth + 1]); }
  }
  return out;
}

/** Count of nodes per depth level, index = depth. */
export function depthHistogram(t) {
  const h = [];
  for (const e of flattenTree(t)) h[e.depth] = (h[e.depth] || 0) + 1;
  return h;
}

/** Draw tree boxes; internal nodes coloured by depth, leaves red. maxDepth limits how deep to draw. */
export function drawTree(ctx, camera, t, opts = {}) {
  const st = { ...TREE_STYLE, ...opts };
  const maxDepth = opts.maxDepth ?? Infinity;
  ctx.lineWidth = st.lineWidth;
  let n = 0;
  for (const e of flattenTree(t)) {
    if (e.depth > maxDepth) continue;
    const r = aabbRect(camera, e.box);
    ctx.strokeStyle = e.leaf ? st.leaf : st.palette[e.depth % st.palette.length];
    ctx.strokeRect(r.x, r.y, r.w, r.h);
    n++;
  }
  return n;
}
