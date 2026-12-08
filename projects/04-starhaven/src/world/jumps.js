// Jump graph: which systems can be reached directly, how far, and what a jump costs.
// Edges = k nearest neighbours within range, plus a minimum spanning tree so the graph is always connected.

export const FUEL_PER_UNIT = 1 / 12; // fuel per map unit
export const DAYS_PER_UNIT = 1 / 30; // travel days per map unit

const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);

/** Fuel needed for a jump of the given length (at least 1). */
export function fuelCost(d) { return Math.max(1, Math.round(d * FUEL_PER_UNIT)); }
/** Days needed for a jump of the given length (at least 1). */
export function jumpDays(d) { return Math.max(1, Math.ceil(d * DAYS_PER_UNIT)); }

/**
 * Build the jump graph for a galaxy.
 * Returns { edges: [{a,b,distance,fuel,days}], adj: Map<id, [{to,distance,fuel,days}]> }.
 */
export function buildJumpGraph(galaxy, { neighbours = 3, maxRange = 150 } = {}) {
  const sys = galaxy.systems;
  const key = (a, b) => (a < b ? `${a}-${b}` : `${b}-${a}`);
  const chosen = new Map();
  const add = (a, b) => { if (a !== b) chosen.set(key(a, b), [Math.min(a, b), Math.max(a, b)]); };

  for (const s of sys) {
    sys
      .filter((o) => o.id !== s.id)
      .map((o) => ({ id: o.id, d: dist(s, o) }))
      .filter((o) => o.d <= maxRange)
      .sort((p, q) => p.d - q.d || p.id - q.id)
      .slice(0, neighbours)
      .forEach((o) => add(s.id, o.id));
  }

  // Prim's MST guarantees connectivity regardless of range.
  if (sys.length) {
    const inTree = new Set([sys[0].id]);
    while (inTree.size < sys.length) {
      let best = null;
      for (const a of inTree) {
        for (const o of sys) {
          if (inTree.has(o.id)) continue;
          const d = dist(sys[a], o);
          if (!best || d < best.d || (d === best.d && (a < best.a || o.id < best.b))) best = { a, b: o.id, d };
        }
      }
      add(best.a, best.b);
      inTree.add(best.b);
    }
  }

  const adj = new Map(sys.map((s) => [s.id, []]));
  const edges = [...chosen.values()]
    .sort((p, q) => p[0] - q[0] || p[1] - q[1])
    .map(([a, b]) => {
      const d = Math.round(dist(sys[a], sys[b]) * 10) / 10;
      const e = { a, b, distance: d, fuel: fuelCost(d), days: jumpDays(d) };
      adj.get(a).push({ to: b, distance: d, fuel: e.fuel, days: e.days });
      adj.get(b).push({ to: a, distance: d, fuel: e.fuel, days: e.days });
      return e;
    });
  return { edges, adj };
}

/** Direct jump options from a system, optionally filtered by available fuel. */
export function jumpsFrom(graph, id, fuel = Infinity) {
  return (graph.adj.get(id) ?? []).filter((j) => j.fuel <= fuel);
}

/** Direct edge between two systems, or null. */
export function edgeBetween(graph, a, b) {
  return (graph.adj.get(a) ?? []).find((j) => j.to === b) ?? null;
}

/** True when every system is reachable from system 0. */
export function isConnected(graph) {
  const ids = [...graph.adj.keys()];
  if (!ids.length) return true;
  const seen = new Set([ids[0]]);
  const stack = [ids[0]];
  while (stack.length) for (const j of graph.adj.get(stack.pop())) if (!seen.has(j.to)) { seen.add(j.to); stack.push(j.to); }
  return seen.size === ids.length;
}
