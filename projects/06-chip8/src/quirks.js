// Quirk flags: the places where CHIP-8 interpreters historically disagree, plus named presets.

/** Every quirk flag with its meaning. Unknown keys are rejected so typos fail loudly. */
export const QUIRK_FLAGS = {
  shiftUsesVy: '8xy6/8xyE shift Vy into Vx (original) instead of shifting Vx in place',
  loadStoreIncrementsI: 'Fx55/Fx65 leave I = I + x + 1 afterwards (original) instead of unchanged',
  jumpWithVx: 'Bxnn jumps to xnn + Vx (SUPER-CHIP) instead of nnn + V0',
  wrapSprites: 'Sprite pixels past a screen edge wrap around instead of being clipped',
  displayWait: 'Dxyn waits for the next 60 Hz vblank tick before drawing (original; caps draws at 60/s)',
};

/** Named presets. `default` matches the behaviour the machine had before quirks existed. */
export const PRESETS = {
  default: { shiftUsesVy: true, loadStoreIncrementsI: false, jumpWithVx: false, wrapSprites: false, displayWait: false },
  cosmac: { shiftUsesVy: true, loadStoreIncrementsI: true, jumpWithVx: false, wrapSprites: false, displayWait: true },
  superchip: { shiftUsesVy: false, loadStoreIncrementsI: false, jumpWithVx: true, wrapSprites: false, displayWait: false },
  modern: { shiftUsesVy: false, loadStoreIncrementsI: false, jumpWithVx: false, wrapSprites: true, displayWait: false },
};

/**
 * Build a quirk set from a preset name and/or explicit overrides.
 * @param {string | Partial<typeof PRESETS.default>} [spec] preset name, or an object of overrides on `default`
 * @param {Partial<typeof PRESETS.default>} [overrides] extra overrides applied after a preset name
 */
export function makeQuirks(spec = 'default', overrides = {}) {
  let base;
  if (typeof spec === 'string') {
    if (!(spec in PRESETS)) throw new RangeError(`unknown quirk preset "${spec}" (try ${Object.keys(PRESETS).join(', ')})`);
    base = PRESETS[spec];
  } else {
    base = { ...PRESETS.default, ...spec };
  }
  const q = { ...base, ...overrides };
  for (const k of Object.keys(q)) {
    if (!(k in QUIRK_FLAGS)) throw new RangeError(`unknown quirk flag "${k}"`);
    q[k] = Boolean(q[k]);
  }
  return Object.freeze(q);
}

/** Name of the preset exactly equal to `quirks`, or null for a custom mix. */
export function presetName(quirks) {
  for (const [name, p] of Object.entries(PRESETS)) {
    if (Object.keys(p).every((k) => p[k] === quirks[k])) return name;
  }
  return null;
}
