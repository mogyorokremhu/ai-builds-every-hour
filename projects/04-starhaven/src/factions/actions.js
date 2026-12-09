// Actions that change reputation: a fixed rule table plus ripple effects on rivals.
import { changeRep, ensureReputation } from './reputation.js';
import { isIllegal } from '../economy/goods.js';

/** Which factions dislike each other: helping one slightly annoys its rival. */
export const RIVALS = {
  terran: ['kharn'],
  kharn: ['terran', 'sylvari'],
  guild: [],
  sylvari: ['kharn'],
  void: ['terran', 'guild'],
};

/** Base reputation deltas. `actor` = faction owning the place/ship; `rivalShare` = signed fraction of the delta passed to rivals. */
export const ACTION_RULES = {
  tradeContraband: { delta: -3, perUnit: true, cap: -20, rivalShare: 0, text: 'Smuggling' },
  tradeContrabandVoid: { delta: 2, perUnit: true, cap: 10, rivalShare: 0, text: 'Black-market business' },
  killPatrol: { delta: -25, rivalShare: -0.3, text: 'Destroyed a patrol' },
  killPirate: { delta: 6, rivalShare: 0, text: 'Pirate slain' },
  completeContract: { delta: 8, rivalShare: -0.25, text: 'Work completed' },
  failContract: { delta: -6, rivalShare: 0, text: 'Contract failed' },
  fleePatrol: { delta: -4, rivalShare: 0, text: 'Fled a patrol' },
  payFine: { delta: 3, rivalShare: 0, text: 'Paid a fine' },
};

/**
 * Apply an action. `ctx`: { faction, qty?, goodId? }. Returns a list of
 * { faction, changed, text, standingAfter } entries (only non-zero changes).
 */
export function applyAction(state, action, ctx) {
  const rule = ACTION_RULES[action];
  if (!rule) throw new Error(`unknown action ${action}`);
  ensureReputation(state);
  let delta = rule.delta;
  if (rule.perUnit) {
    const n = Math.max(1, ctx.qty || 1);
    delta = rule.delta * n;
    delta = rule.cap < 0 ? Math.max(rule.cap, delta) : Math.min(rule.cap, delta);
  }
  const out = [];
  const push = (faction, d, text) => {
    const r = changeRep(state, faction, d);
    if (r.changed !== 0) out.push({ faction, changed: r.changed, text, standingAfter: r.standingAfter });
  };
  push(ctx.faction, delta, rule.text);
  // rivalShare is signed relative to the actor's delta: negative = rivals feel the opposite way.
  if (rule.rivalShare) {
    const rd = Math.round(delta * rule.rivalShare);
    if (rd !== 0) for (const rv of RIVALS[ctx.faction] || []) push(rv, rd, `${rule.text} (rival)`);
  }
  return out;
}

/** Reputation reaction to trading a good in a faction's space. Legal goods change nothing. */
export function onTrade(state, goodId, qty, factionId) {
  if (!isIllegal(goodId)) return [];
  const action = factionId === 'void' ? 'tradeContrabandVoid' : 'tradeContraband';
  return applyAction(state, action, { faction: factionId, qty, goodId });
}

/** Reputation reaction to winning a fight against a ship of `kind` ('patrol' | 'pirate' | ...). */
export function onKill(state, kind, factionId) {
  if (kind === 'patrol') return applyAction(state, 'killPatrol', { faction: factionId });
  if (kind === 'pirate') return applyAction(state, 'killPirate', { faction: factionId });
  return [];
}
