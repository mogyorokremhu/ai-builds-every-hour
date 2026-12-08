// Procedural galaxy generator: systems with names, positions, star types, planets and stations.
import { RNG } from '../core/rng.js';

export const STAR_TYPES = [
  { id: 'M', name: 'Red dwarf', color: '#ff8a65', weight: 38 },
  { id: 'K', name: 'Orange dwarf', color: '#ffb74d', weight: 24 },
  { id: 'G', name: 'Yellow star', color: '#fff176', weight: 16 },
  { id: 'F', name: 'White star', color: '#f5f5f5', weight: 10 },
  { id: 'A', name: 'Blue-white star', color: '#b3e5fc', weight: 6 },
  { id: 'B', name: 'Blue giant', color: '#82b1ff', weight: 3 },
  { id: 'N', name: 'Neutron star', color: '#e1bee7', weight: 2 },
  { id: 'W', name: 'White dwarf', color: '#cfd8dc', weight: 1 },
];

export const PLANET_KINDS = ['rocky', 'ocean', 'desert', 'ice', 'gas giant', 'volcanic', 'garden', 'barren'];
export const STATION_KINDS = ['trade hub', 'mining outpost', 'research lab', 'shipyard', 'refinery', 'frontier dock'];

const PREFIX = ['Al', 'Be', 'Cor', 'Dra', 'El', 'Fen', 'Gal', 'Hy', 'Io', 'Kar', 'Lyr', 'Mer', 'Nov', 'Or', 'Pyr', 'Qua', 'Ras', 'Sol', 'Tau', 'Ul', 'Vega', 'Wex', 'Xan', 'Yor', 'Zen'];
const MIDDLE = ['a', 'e', 'i', 'o', 'u', 'an', 'en', 'ar', 'or', 'ul', 'is', 'ath'];
const SUFFIX = ['ra', 'ton', 'dis', 'lon', 'mar', 'nis', 'phis', 'rax', 'sar', 'tis', 'vus', 'zar', 'on', 'ia'];

/** Pronounceable unique-ish name. */
export function makeName(rng) {
  return rng.pick(PREFIX) + rng.pick(MIDDLE) + rng.pick(SUFFIX);
}

function distance(a, b) {
  return Math.hypot(a.x - b.x, a.y - b.y);
}

/**
 * Generate a galaxy. Returns { seed, width, height, systems: [...] }.
 * Systems are placed by rejection sampling so none sit closer than minDist.
 */
export function generateGalaxy(seed, { count, width = 1000, height = 700, minDist = 55 } = {}) {
  const rng = new RNG(`galaxy:${seed}`);
  const n = count ?? rng.int(60, 90);
  const systems = [];
  const usedNames = new Set();
  let dist = minDist;
  let attempts = 0;

  while (systems.length < n) {
    const x = rng.float(30, width - 30);
    const y = rng.float(30, height - 30);
    if (systems.every((s) => distance(s, { x, y }) >= dist)) {
      systems.push({ x: Math.round(x * 10) / 10, y: Math.round(y * 10) / 10 });
      attempts = 0;
    } else if (++attempts > 400) {
      dist *= 0.9; // relax spacing if the map is crowded
      attempts = 0;
    }
  }

  return {
    seed,
    width,
    height,
    systems: systems.map((pos, id) => {
      let name = makeName(rng);
      for (let k = 2; usedNames.has(name); k++) name = `${makeName(rng)}-${k}`;
      usedNames.add(name);
      const star = rng.weighted(STAR_TYPES.map((t) => [t.id, t.weight]));
      const planets = Array.from({ length: rng.int(0, 5) }, (_, i) => ({
        name: `${name} ${'bcdefgh'[i]}`,
        kind: rng.pick(PLANET_KINDS),
        population: rng.chance(0.4) ? Math.round(Math.abs(rng.gaussian(2, 3)) * 10) / 10 : 0,
      }));
      const stations = rng.chance(0.65)
        ? Array.from({ length: rng.chance(0.2) ? 2 : 1 }, (_, i) => ({
            name: `${name} Station${i ? ' II' : ''}`,
            kind: rng.pick(STATION_KINDS),
          }))
        : [];
      return { id, name, x: pos.x, y: pos.y, star, planets, stations };
    }),
  };
}
