// Goods catalogue: every tradeable commodity with base price, cargo volume and legality.
// legality: 'legal' | 'restricted' (legal only in some factions) | 'contraband' (illegal everywhere).

export const GOODS = [
  { id: 'food',      name: 'Foodstuffs',      base: 20,   volume: 1, legality: 'legal',      category: 'basic' },
  { id: 'water',     name: 'Ice & Water',     base: 12,   volume: 1, legality: 'legal',      category: 'basic' },
  { id: 'ore',       name: 'Raw Ore',         base: 35,   volume: 2, legality: 'legal',      category: 'industrial' },
  { id: 'fuel',      name: 'Fuel Cells',      base: 45,   volume: 1, legality: 'legal',      category: 'industrial' },
  { id: 'alloys',    name: 'Alloys',          base: 80,   volume: 2, legality: 'legal',      category: 'industrial' },
  { id: 'machinery', name: 'Machinery',       base: 140,  volume: 3, legality: 'legal',      category: 'industrial' },
  { id: 'textiles',  name: 'Textiles',        base: 30,   volume: 1, legality: 'legal',      category: 'consumer' },
  { id: 'luxuries',  name: 'Luxury Goods',    base: 260,  volume: 1, legality: 'legal',      category: 'consumer' },
  { id: 'medicine',  name: 'Medicine',        base: 190,  volume: 1, legality: 'legal',      category: 'tech' },
  { id: 'electron',  name: 'Electronics',     base: 160,  volume: 1, legality: 'legal',      category: 'tech' },
  { id: 'artifacts', name: 'Relics',          base: 520,  volume: 1, legality: 'legal',      category: 'luxury' },
  { id: 'weapons',   name: 'Small Arms',      base: 230,  volume: 2, legality: 'restricted', category: 'military' },
  { id: 'stimulants',name: 'Stimulants',      base: 310,  volume: 1, legality: 'restricted', category: 'consumer' },
  { id: 'slaves',    name: 'Indentured Crew', base: 400,  volume: 2, legality: 'contraband', category: 'black' },
  { id: 'nanites',   name: 'Rogue Nanites',   base: 650,  volume: 1, legality: 'contraband', category: 'black' },
];

const BY_ID = new Map(GOODS.map((g) => [g.id, g]));

export function getGood(id) {
  const g = BY_ID.get(id);
  if (!g) throw new Error(`unknown good: ${id}`);
  return g;
}

export const isIllegal = (id) => getGood(id).legality === 'contraband';

/** Is this good legal to hold/sell under a faction whose banned list is `banned` (array of ids)? */
export function isLegalFor(id, banned = []) {
  const g = getGood(id);
  if (g.legality === 'contraband') return false;
  if (g.legality === 'restricted') return !banned.includes(id);
  return true;
}

export const goodsByCategory = (cat) => GOODS.filter((g) => g.category === cat);
