import test from 'node:test';
import assert from 'node:assert/strict';
import { generateGalaxy } from '../src/world/galaxy.js';
import { buildJumpGraph } from '../src/world/jumps.js';
import { previewRoute } from '../src/ui/routepreview.js';

const g = generateGalaxy('starhaven'), graph = buildJumpGraph(g);

test('preview has one point per path node at system coordinates', () => {
  const p = previewRoute(graph, g, 0, g.systems.length - 1, 'fuel');
  assert.equal(p.points.length, p.route.path.length);
  p.points.forEach((q) => { assert.equal(q.x, g.systems[q.id].x); assert.equal(q.y, g.systems[q.id].y); });
  assert.ok(p.affordable);
  assert.match(p.summary, /jump/);
});
test('same system gives null; low fuel flags stranding', () => {
  assert.equal(previewRoute(graph, g, 3, 3), null);
  const p = previewRoute(graph, g, 0, g.systems.length - 1, 'time', 0);
  assert.equal(p.affordable, false);
  assert.ok(p.strandedAt);
});
