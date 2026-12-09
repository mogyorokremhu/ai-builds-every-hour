// Module catalogue: engines, shields, weapons, scanners, cargo pods. Each fits one hull slot.
export const MODULE_TYPES = ['engine', 'shield', 'weapon', 'scanner', 'cargo'];

export const MODULES = [
  { id: 'ion-drive',     name: 'Ion Drive',        type: 'engine',  price: 4000,  effect: { fuelEff: 0.10 } },
  { id: 'plasma-drive',  name: 'Plasma Drive',     type: 'engine',  price: 12000, effect: { fuelEff: 0.25 } },
  { id: 'deflector',     name: 'Deflector Grid',   type: 'shield',  price: 5000,  effect: { shield: 40 } },
  { id: 'bulwark',       name: 'Bulwark Shield',   type: 'shield',  price: 16000, effect: { shield: 110 } },
  { id: 'pulse-laser',   name: 'Pulse Laser',      type: 'weapon',  price: 6000,  effect: { damage: 12 } },
  { id: 'rail-cannon',   name: 'Rail Cannon',      type: 'weapon',  price: 20000, effect: { damage: 34 } },
  { id: 'missile-rack',  name: 'Missile Rack',     type: 'weapon',  price: 14000, effect: { damage: 26 } },
  { id: 'scanner-mk1',   name: 'Scanner Mk I',     type: 'scanner', price: 3000,  effect: { scanRange: 1 } },
  { id: 'deep-scanner',  name: 'Deep Scanner',     type: 'scanner', price: 11000, effect: { scanRange: 3 } },
  { id: 'cargo-pod',     name: 'Cargo Pod',        type: 'cargo',   price: 3500,  effect: { cargo: 15 } },
  { id: 'bulk-pod',      name: 'Bulk Pod',         type: 'cargo',   price: 9000,  effect: { cargo: 40 } },
  // Rare modules: only awarded by missions, never sold in shops (see missions/rewards.js).
  { id: 'quantum-drive', name: 'Quantum Drive',    type: 'engine',  price: 30000, effect: { fuelEff: 0.35 }, rare: true },
  { id: 'aegis-core',    name: 'Aegis Core',       type: 'shield',  price: 36000, effect: { shield: 180 },   rare: true },
  { id: 'survey-array',  name: 'Survey Array',     type: 'scanner', price: 26000, effect: { scanRange: 5 },  rare: true },
  { id: 'void-pod',      name: 'Void Pod',         type: 'cargo',   price: 24000, effect: { cargo: 70 },     rare: true },
];

/** Modules that can be bought in shops (rare ones are mission rewards only). */
export const SHOP_MODULES = MODULES.filter((m) => !m.rare);
export const RARE_MODULES = MODULES.filter((m) => m.rare);

const BY_ID = new Map(MODULES.map((m) => [m.id, m]));

export function getModule(id) {
  const m = BY_ID.get(id);
  if (!m) throw new Error(`unknown module: ${id}`);
  return m;
}

export const modulesOfType = (type) => MODULES.filter((m) => m.type === type);

/** Sum module effects of a ship into one stats object. Missing stats are 0. */
export function moduleStats(ship) {
  const t = { fuelEff: 0, shield: 0, damage: 0, scanRange: 0, cargo: 0 };
  for (const id of ship.modules) for (const [k, v] of Object.entries(getModule(id).effect)) t[k] += v;
  t.fuelEff = Math.min(t.fuelEff, 0.5); // engines cannot cut fuel use by more than half
  return t;
}
