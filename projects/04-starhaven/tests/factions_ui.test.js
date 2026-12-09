import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame } from '../src/core/state.js';
import { ensureWars, pairKey } from '../src/factions/wars.js';
import { changeRep } from '../src/factions/reputation.js';
import { relation, relationsMatrix, factionHistory, factionRows } from '../src/factions/relations.js';
import { factionView } from '../src/ui/factions.js';

const game = () => newGame('facui');

test('matrix is square, symmetric, with self on the diagonal', () => {
  const s = game(), m = relationsMatrix(s), n = m.ids.length;
  assert.equal(m.cells.length, n);
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
    assert.equal(m.cells[i][j], m.cells[j][i]);
    assert.equal(m.cells[i][j] === 'self', i === j);
  }
});
test('a declared war shows as war in both directions', () => {
  const s = game(), [a, b] = s.galaxy.factions.map((f) => f.id);
  ensureWars(s).pairs.push({ key: pairKey(a, b), a, b, since: 1 });
  assert.equal(relation(s, a, b), 'war'); assert.equal(relation(s, b, a), 'war');
  assert.ok(factionRows(s).find((r) => r.id === a).enemies.includes(b));
});
test('history is newest first and phrased from the faction viewpoint', () => {
  const s = game(), [a, b] = s.galaxy.factions.map((f) => f.id);
  const w = ensureWars(s);
  w.history.push({ day: 5, type: 'war', a, b }, { day: 15, type: 'capture', from: b, to: a, system: 3 }, { day: 25, type: 'capture', from: a, to: b, system: 4 });
  const h = factionHistory(s, a);
  assert.deepEqual(h.map((x) => x.day), [25, 15, 5]);
  assert.match(h[0].text, /^Lost system 4/); assert.match(h[1].text, /^Captured system 3/); assert.match(h[2].text, /^War declared/);
  assert.equal(factionHistory(s, a, 2).length, 2);
});
test('rows carry standing from reputation and the view has one matrix row per faction', () => {
  const s = game(), id = s.galaxy.factions[0].id;
  changeRep(s, id, 50);
  const v = factionView(s);
  assert.equal(v.matrix.length, s.galaxy.factions.length);
  assert.equal(v.rows[0].standing, 'Trusted');
  assert.equal(v.rows.reduce((t, r) => t + r.systems, 0), s.galaxy.systems.length);
});
