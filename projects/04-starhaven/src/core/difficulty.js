// Difficulty presets and start types for new games. Pure data + small helpers; the game
// stores only `state.settings = { difficulty, start }` and looks multipliers up here.

export const DIFFICULTIES = {
  easy:   { label: 'Easy',   startCredits: 1500, priceSpread: 0.9,  pirateDamage: 0.75, rewardMult: 1.15, repairCost: 0.8, xpMult: 1.25, permadeath: false },
  normal: { label: 'Normal', startCredits: 1000, priceSpread: 1.0,  pirateDamage: 1.0,  rewardMult: 1.0,  repairCost: 1.0, xpMult: 1.0,  permadeath: false },
  hard:   { label: 'Hard',   startCredits: 700,  priceSpread: 1.15, pirateDamage: 1.3,  rewardMult: 0.9,  repairCost: 1.25, xpMult: 0.9, permadeath: false },
  ironman:{ label: 'Ironman',startCredits: 500,  priceSpread: 1.25, pirateDamage: 1.5,  rewardMult: 0.85, repairCost: 1.5, xpMult: 0.8,  permadeath: true },
};

export const START_TYPES = {
  trader:   { label: 'Merchant',  blurb: 'Extra credits, no fuel reserve bonus.', credits: 1.25, fuel: 1.0, skillPoints: 0, rep: {} },
  explorer: { label: 'Explorer',  blurb: 'Full tanks and a head start on skills.', credits: 0.8, fuel: 1.5, skillPoints: 1, rep: {} },
  fugitive: { label: 'Fugitive',  blurb: 'Poor, wanted by the law, with a sharper edge.', credits: 0.6, fuel: 1.0, skillPoints: 2, rep: { law: -25 } },
};

export const DEFAULT_SETTINGS = { difficulty: 'normal', start: 'trader' };

/** Normalise user input (URL params, form) to valid settings. Unknown values fall back to defaults. */
export function normalizeSettings(input = {}) {
  const difficulty = Object.hasOwn(DIFFICULTIES, input.difficulty) ? input.difficulty : DEFAULT_SETTINGS.difficulty;
  const start = Object.hasOwn(START_TYPES, input.start) ? input.start : DEFAULT_SETTINGS.start;
  return { difficulty, start };
}

/** Starting credits for a settings pair (rounded to 10). */
export function startingCredits(settings) {
  const s = normalizeSettings(settings);
  return Math.round((DIFFICULTIES[s.difficulty].startCredits * START_TYPES[s.start].credits) / 10) * 10;
}

/** Difficulty record for a state (defaults to Normal for old saves without settings). */
export function difficultyOf(state) {
  return DIFFICULTIES[normalizeSettings(state?.settings).difficulty];
}

/** Single multiplier lookup, e.g. modifier(state, 'pirateDamage'). */
export function modifier(state, key) {
  return difficultyOf(state)[key];
}

/** Apply start-type bonuses to a freshly created state (mutates and returns it). */
export function applyStartType(state) {
  const st = START_TYPES[normalizeSettings(state.settings).start];
  state.player.skillPoints = (state.player.skillPoints ?? 0) + st.skillPoints;
  state.player.fuelBonus = st.fuel;
  state.player.startRep = { ...st.rep };
  return state;
}

/** Human-readable summary lines for the new-game screen. */
export function describeSettings(input) {
  const s = normalizeSettings(input);
  const d = DIFFICULTIES[s.difficulty];
  const t = START_TYPES[s.start];
  return [
    `${d.label} — ${t.label}: ${t.blurb}`,
    `Start credits: ${startingCredits(s)}`,
    `Pirate damage x${d.pirateDamage}, rewards x${d.rewardMult}, repairs x${d.repairCost}, XP x${d.xpMult}`,
    d.permadeath ? 'Permadeath: a lost ship ends the run.' : 'Ship loss is survivable.',
  ];
}
