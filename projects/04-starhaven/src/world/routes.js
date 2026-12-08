// Route planner: Dijkstra over the jump graph, optimising fuel or time.

/**
 * Cheapest route from `from` to `to`. mode: 'fuel' | 'time' | 'distance'.
 * Returns { path:[ids], jumps, fuel, days, distance } or null if unreachable.
 * Ties break on fewer jumps, then lower id, so results are deterministic.
 */
export function planRoute(graph, from, to, mode = 'fuel') {
  const w = { fuel: (j) => j.fuel, time: (j) => j.days, distance: (j) => j.distance }[mode];
  if (!w) throw new Error(`unknown mode ${mode}`);
  if (!graph.adj.has(from) || !graph.adj.has(to)) return null;
  const best = new Map([[from, { cost: 0, hops: 0 }]]);
  const prev = new Map();
  const done = new Set();
  for (;;) {
    let cur = null;
    for (const [id, v] of best) {
      if (done.has(id)) continue;
      if (cur === null || v.cost < best.get(cur).cost || (v.cost === best.get(cur).cost && (v.hops < best.get(cur).hops || (v.hops === best.get(cur).hops && id < cur)))) cur = id;
    }
    if (cur === null) return null;
    if (cur === to) break;
    done.add(cur);
    const c = best.get(cur);
    for (const j of graph.adj.get(cur)) {
      const cost = c.cost + w(j), hops = c.hops + 1, old = best.get(j.to);
      if (!old || cost < old.cost || (cost === old.cost && hops < old.hops)) {
        best.set(j.to, { cost, hops });
        prev.set(j.to, { from: cur, edge: j });
      }
    }
  }
  const path = [to];
  let fuel = 0, days = 0, distance = 0;
  for (let at = to; at !== from; ) {
    const p = prev.get(at);
    fuel += p.edge.fuel; days += p.edge.days; distance += p.edge.distance;
    path.push(p.from); at = p.from;
  }
  path.reverse();
  return { path, jumps: path.length - 1, fuel, days, distance: Math.round(distance * 10) / 10 };
}

/** Can a ship with `fuelLeft` fly this route? Returns the first unaffordable leg index or -1. */
export function firstUnaffordableLeg(graph, route, fuelLeft) {
  let f = fuelLeft;
  for (let i = 0; i < route.path.length - 1; i++) {
    const j = graph.adj.get(route.path[i]).find((e) => e.to === route.path[i + 1]);
    f -= j.fuel;
    if (f < 0) return i;
  }
  return -1;
}
