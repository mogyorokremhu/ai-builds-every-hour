// Per-system markets: supply, demand and production/consumption derived from the system's stations/planets.
import { GOODS } from './goods.js';

/** Production (+) and consumption (-) per day-unit by station kind. */
export const STATION_PROFILES = {
  'trade hub':      { luxuries: 1, electron: 1, food: -1, textiles: 1 },
  'mining outpost': { ore: 3, water: 1, food: -2, machinery: -2 },
  'research lab':   { electron: 2, medicine: 2, artifacts: 1, fuel: -1, alloys: -1 },
  'shipyard':       { machinery: 2, alloys: -3, electron: -1, fuel: -1 },
  'refinery':       { fuel: 3, alloys: 2, ore: -3, water: -1 },
  'frontier dock':  { food: -1, weapons: 1, stimulants: 1, nanites: 1, slaves: 1 },
};
export const PLANET_PROFILES = {
  garden:  { food: 2, textiles: 1 },
  ocean:   { food: 1, water: 2 },
  ice:     { water: 3 },
  rocky:   { ore: 1 },
  desert:  { artifacts: 1, ore: 1 },
  volcanic:{ ore: 2, alloys: 1 },
  barren:  { ore: 1 },
  'gas giant': { fuel: 2 },
};

/** Net flow per good for a system: positive = producer, negative = consumer. */
export function systemFlows(system) {
  const flows = {};
  const add = (prof) => { for (const [k, v] of Object.entries(prof || {})) flows[k] = (flows[k] || 0) + v; };
  for (const st of system.stations || []) add(STATION_PROFILES[st.kind || st]);
  for (const p of system.planets || []) add(PLANET_PROFILES[p.kind || p]);
  return flows;
}

const TARGET_STOCK = 100;

/** Build a market: {goodId: {supply, demand, flow}}. Producers start oversupplied, consumers undersupplied. */
export function createMarket(system) {
  const flows = systemFlows(system);
  const entries = {};
  for (const g of GOODS) {
    const flow = flows[g.id] || 0;
    const supply = Math.max(5, Math.round(TARGET_STOCK * (1 + 0.25 * flow)));
    const demand = Math.max(5, Math.round(TARGET_STOCK * (1 - 0.2 * flow)));
    entries[g.id] = { supply, demand, flow };
  }
  return entries;
}

/** Scarcity ratio demand/supply; >1 means prices above base. */
export const scarcity = (e) => e.demand / e.supply;
