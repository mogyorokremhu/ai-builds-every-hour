// XP and levels. XP is earned from trading (profit), fighting (enemy hull armour) and exploring
// (first visit to a system). State lives in `player.xp` (total), `player.xpLog` (per-source totals).
import { getHull } from '../ship/hulls.js';
import { addLog } from '../core/state.js';

export const MAX_LEVEL = 30;
/** Total XP needed to reach a level: 0 at level 1, gently quadratic growth. */
export const xpForLevel = (level) => (level <= 1 ? 0 : Math.round(60 * (level - 1) ** 1.6));

/** Level for a given total XP (1..MAX_LEVEL). */
export function levelFromXp(xp) {
  let lv = 1;
  while (lv < MAX_LEVEL && xp >= xpForLevel(lv + 1)) lv++;
  return lv;
}

export function ensureProgress(player) {
  player.xp ||= 0;
  player.xpLog ||= { trade: 0, combat: 0, explore: 0 };
  return player;
}

/** Progress inside the current level: {level, xp, into, needed, pct}. */
export function progressInfo(player) {
  ensureProgress(player);
  const level = levelFromXp(player.xp);
  const base = xpForLevel(level), next = level >= MAX_LEVEL ? base : xpForLevel(level + 1);
  const into = player.xp - base, needed = next - base;
  return { level, xp: player.xp, into, needed, pct: needed ? Math.min(1, into / needed) : 1 };
}

/** Add XP from a source. Returns {gained, level, levelsGained, skillPoints}. Each level-up grants 1 skill point. */
export function awardXp(state, source, amount) {
  const p = ensureProgress(state.player);
  const gained = Math.max(0, Math.floor(amount));
  if (!gained) return { gained: 0, level: levelFromXp(p.xp), levelsGained: 0, skillPoints: p.skillPoints || 0 };
  const before = levelFromXp(p.xp);
  p.xp += gained;
  p.xpLog[source] = (p.xpLog[source] || 0) + gained;
  const after = levelFromXp(p.xp);
  const levelsGained = after - before;
  if (levelsGained > 0) {
    p.skillPoints = (p.skillPoints || 0) + levelsGained;
    addLog(state, `Level up! You are now level ${after}.`);
  }
  return { gained, level: after, levelsGained, skillPoints: p.skillPoints || 0 };
}

/** XP for a completed sale: 1 XP per 40 credits of profit, +1 for any sale, nothing extra for losses. */
export const tradeXp = (profit) => 1 + Math.max(0, Math.floor(profit / 40));
/** XP for destroying a ship: scales with the enemy hull's armour. */
export const combatXp = (hullId) => Math.round(getHull(hullId).armour * 0.8) + 10;
/** XP for first-time arrival in a system. */
export const EXPLORE_XP = 15;

export const onSale = (state, sale) => (sale.ok ? awardXp(state, 'trade', tradeXp(sale.profit)) : null);
export const onKill = (state, hullId) => awardXp(state, 'combat', combatXp(hullId));
/** Call BEFORE moveTo() adds the system to `visited`: awards XP only the first time. */
export function onArrive(state, systemId) {
  return state.player.visited.includes(systemId) ? null : awardXp(state, 'explore', EXPLORE_XP);
}
