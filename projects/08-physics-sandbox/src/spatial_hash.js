// Uniform spatial hash grid broadphase. Each box is registered in every cell it covers;
// pairs come from bodies that share a cell. Results match findPairsBrute exactly.
import { overlaps } from './aabb.js';
import { bodyAABB, canPair } from './broadphase_brute.js';

/** Create an empty grid with the given square cell size. */
export function createGrid(cellSize = 2) {
  if (!(cellSize > 0)) throw new RangeError('cellSize must be positive');
  return { cellSize, cells: new Map() };
}

const key = (cx, cy) => `${cx},${cy}`;

/** Cell index range [x0,x1,y0,y1] covered by a box. */
export function cellRange(grid, box) {
  const s = grid.cellSize;
  return [Math.floor(box.min.x / s), Math.floor(box.max.x / s), Math.floor(box.min.y / s), Math.floor(box.max.y / s)];
}

/** Empty the grid and insert all bodies. Returns the grid. */
export function fillGrid(grid, bodies, boxOf = bodyAABB) {
  grid.cells.clear();
  for (const body of bodies) {
    const box = boxOf(body);
    if (!box) continue;
    const [x0, x1, y0, y1] = cellRange(grid, box);
    const entry = { body, box };
    for (let cx = x0; cx <= x1; cx++) {
      for (let cy = y0; cy <= y1; cy++) {
        const k = key(cx, cy);
        let list = grid.cells.get(k);
        if (!list) grid.cells.set(k, (list = []));
        list.push(entry);
      }
    }
  }
  return grid;
}

/** Sorted, de-duplicated [idA, idB] pairs (idA < idB) from shared cells. */
export function gridPairs(grid) {
  const seen = new Set();
  const pairs = [];
  for (const list of grid.cells.values()) {
    for (let i = 0; i < list.length; i++) {
      for (let j = i + 1; j < list.length; j++) {
        const a = list[i], b = list[j];
        const ia = a.body.id, ib = b.body.id;
        const lo = ia < ib ? ia : ib, hi = ia < ib ? ib : ia;
        const k = lo * 4294967296 + hi;
        if (seen.has(k)) continue;
        seen.add(k);
        if (canPair(a.body, b.body) && overlaps(a.box, b.box)) pairs.push([lo, hi]);
      }
    }
  }
  return pairs.sort((p, q) => p[0] - q[0] || p[1] - q[1]);
}

/** Pick a cell size from the average box extent (about 1.5x the mean largest side). */
export function suggestCellSize(bodies, boxOf = bodyAABB) {
  let sum = 0, n = 0;
  for (const b of bodies) {
    const box = boxOf(b);
    if (box) { sum += Math.max(box.max.x - box.min.x, box.max.y - box.min.y); n++; }
  }
  return n ? Math.max(1e-3, (sum / n) * 1.5) : 1;
}

/** One-shot convenience: pairs for a list of bodies. */
export function findPairsGrid(bodies, cellSize, boxOf = bodyAABB) {
  const grid = createGrid(cellSize ?? suggestCellSize(bodies, boxOf));
  return gridPairs(fillGrid(grid, bodies, boxOf));
}

export const worldPairsGrid = (world, cellSize, boxOf) => findPairsGrid(world.bodies, cellSize, boxOf);
