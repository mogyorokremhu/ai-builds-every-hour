// Relations between factions: a pairwise matrix (war / tense / neutral / allied) derived from
// the wars table and territory adjacency, plus per-faction history for the faction UI panel.
import { atWar, ensureWars, frontier } from './wars.js';
import { getRep, standingFor } from './reputation.js';

/** Relation of two factions: 'self', 'war', 'tense' (shared border, no war) or 'peace'. */
export function relation(state, a, b) {
  if (a === b) return 'self';
  if (atWar(state, a, b)) return 'war';
  return frontier(state, a, b).length ? 'tense' : 'peace';
}

/** Symmetric matrix: { ids, cells[i][j] } with relation strings. */
export function relationsMatrix(state) {
  const ids = state.galaxy.factions.map((f) => f.id);
  return { ids, cells: ids.map((a) => ids.map((b) => relation(state, a, b))) };
}

/** Wars/peace/captures involving a faction, newest first, with a one-line text each. */
export function factionHistory(state, factionId, limit = 8) {
  const name = (id) => (state.galaxy.factions.find((f) => f.id === id) || { name: id }).name;
  const items = ensureWars(state).history.filter((h) => h.a === factionId || h.b === factionId || h.from === factionId || h.to === factionId);
  return items.slice(-limit).reverse().map((h) => {
    const other = name(h.a === factionId ? h.b : h.a);
    let text;
    if (h.type === 'war') text = `War declared with ${other}`;
    else if (h.type === 'peace') text = `Peace signed with ${other}`;
    else if (h.to === factionId) text = `Captured system ${h.system} from ${name(h.from)}`;
    else text = `Lost system ${h.system} to ${name(h.to)}`;
    return { day: h.day, type: h.type, text };
  });
}

/** One row per faction for the panel: territory, standing with the player, enemies, recent history. */
export function factionRows(state) {
  return state.galaxy.factions.map((f) => {
    const rep = getRep(state, f.id);
    return {
      id: f.id, name: f.name, color: f.color, trait: f.trait,
      systems: state.galaxy.systems.filter((s) => s.owner === f.id).length,
      rep, standing: standingFor(rep).name,
      enemies: state.galaxy.factions.filter((o) => o.id !== f.id && atWar(state, f.id, o.id)).map((o) => o.id),
      history: factionHistory(state, f.id, 3),
    };
  });
}
