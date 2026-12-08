// Hull classes: the base chassis of every ship. Modules (later tasks) fill the slots.
export const HULLS = [
  { id: 'skiff',     name: 'Skiff',          cargo: 20,  fuel: 30,  armour: 20,  slots: 1, price: 6000,    role: 'starter' },
  { id: 'courier',   name: 'Courier',        cargo: 35,  fuel: 60,  armour: 30,  slots: 2, price: 18000,   role: 'fast hauler' },
  { id: 'freighter', name: 'Freighter',      cargo: 120, fuel: 50,  armour: 60,  slots: 3, price: 52000,   role: 'bulk hauler' },
  { id: 'corvette',  name: 'Corvette',       cargo: 40,  fuel: 55,  armour: 90,  slots: 4, price: 70000,   role: 'light warship' },
  { id: 'explorer',  name: 'Explorer',       cargo: 50,  fuel: 140, armour: 50,  slots: 4, price: 85000,   role: 'long range' },
  { id: 'frigate',   name: 'Frigate',        cargo: 70,  fuel: 70,  armour: 160, slots: 5, price: 190000,  role: 'warship' },
  { id: 'leviathan', name: 'Leviathan Hauler', cargo: 400, fuel: 90, armour: 140, slots: 6, price: 420000, role: 'capital hauler' },
];

const BY_ID = new Map(HULLS.map((h) => [h.id, h]));

export function getHull(id) {
  const h = BY_ID.get(id);
  if (!h) throw new Error(`unknown hull: ${id}`);
  return h;
}

export const STARTER_HULL = 'skiff';

/** Hulls the player can afford with `credits` (optionally after a trade-in value). */
export const affordableHulls = (credits, tradeIn = 0) => HULLS.filter((h) => h.price <= credits + tradeIn);

/** Create a fresh ship instance of a hull class. */
export function createShip(hullId) {
  const h = getHull(hullId);
  return { hull: h.id, fuel: h.fuel, armour: h.armour, modules: [], hold: {} };
}
