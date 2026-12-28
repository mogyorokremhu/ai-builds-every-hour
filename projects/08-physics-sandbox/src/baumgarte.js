// Baumgarte position correction 5.5: converts penetration depth (beyond a slop allowance) into an
// extra separating velocity bias, so overlapping bodies are pushed apart over a few frames.

export const DEFAULT_BETA = 0.2; // fraction of the error corrected per step
export const DEFAULT_SLOP = 0.005; // penetration tolerated without correction (keeps contacts stable)
export const DEFAULT_MAX_CORRECTION = 0.2; // cap on corrective speed contribution (units of length per step)

/**
 * Bias velocity for one manifold point. `separation` is negative when penetrating.
 * bias = beta / dt * max(-separation - slop, 0), clamped to maxCorrection / dt.
 */
export function baumgarteBias(separation, dt, opts = {}) {
  const { beta = DEFAULT_BETA, slop = DEFAULT_SLOP, maxCorrection = DEFAULT_MAX_CORRECTION } = opts;
  if (!(dt > 0)) return 0;
  const depth = Math.max(-separation - slop, 0);
  return Math.min((beta * depth) / dt, maxCorrection / dt);
}

/**
 * Write p.bias on every point of every contact. Existing bias values (e.g. restitution targets)
 * are kept when larger: the solver drives relative normal velocity up to max(both).
 * @returns number of points that received a positive Baumgarte bias.
 */
export function applyBaumgarte(contacts, dt, opts = {}) {
  let corrected = 0;
  for (const c of contacts) {
    for (const p of c.points) {
      const b = baumgarteBias(p.separation, dt, opts);
      if (b > 0) corrected++;
      p.baumgarteBias = b;
      p.bias = Math.max(p.restitutionBias ?? p.bias ?? 0, b);
    }
  }
  return corrected;
}
