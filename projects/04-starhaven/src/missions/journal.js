// Contract lifecycle: accept -> track -> complete / fail / abandon, with deadlines in game days.
// Active contracts live in `state.missions` = { active: [], history: [] } (plain JSON, old-save safe).
import { addCargo, removeCargo, freeVolume } from '../ship/hold.js';
import { ensureShip } from '../ship/overview.js';
import { changeRep } from '../factions/reputation.js';
import { addLog } from '../core/state.js';
import { boardFor } from './board.js';
import { settleBonus } from './rewards.js';

export const MAX_ACTIVE = 5;
export const HISTORY_CAP = 40;
export const FAIL_REP = -3;
export const WIN_REP = 2;
export const ABANDON_REP = -1;

/** Make sure the mission record exists (older saves have none). */
export function ensureMissions(state) {
  if (!state.missions) state.missions = { active: [], history: [] };
  return state.missions;
}

const finish = (state, c, status, extra = {}) => {
  const m = ensureMissions(state);
  m.active = m.active.filter((x) => x.id !== c.id);
  Object.assign(c, { status, endDay: state.day }, extra);
  m.history.unshift(c);
  if (m.history.length > HISTORY_CAP) m.history.length = HISTORY_CAP;
  return c;
};

/** Days left before the deadline (can be negative). */
export const daysLeft = (state, c) => c.dueDay - state.day;

/** Check whether a contract on the current board can be accepted; returns {ok, reason}. */
export function canAccept(state, contractId) {
  const m = ensureMissions(state);
  const c = boardFor(state, state.player.location).find((x) => x.id === contractId);
  if (!c) return { ok: false, reason: 'not on this board' };
  if (m.active.some((x) => x.id === c.id) || m.history.some((x) => x.id === c.id)) return { ok: false, reason: 'already taken' };
  if (m.active.length >= MAX_ACTIVE) return { ok: false, reason: 'journal full' };
  if (c.type === 'delivery') {
    const ship = ensureShip(state.player);
    if (freeVolume(ship) < c.qty) return { ok: false, reason: 'not enough cargo space' };
  }
  return { ok: true, contract: c };
}

/** Accept a contract from the local board. Delivery goods are loaded into the hold. */
export function acceptContract(state, contractId) {
  const chk = canAccept(state, contractId);
  if (!chk.ok) return chk;
  const c = { ...chk.contract, status: 'active', acceptedDay: state.day, dueDay: state.day + chk.contract.deadline, stage: 'outbound' };
  if (c.type === 'delivery') addCargo(ensureShip(state.player), c.goodId, c.qty);
  ensureMissions(state).active.push(c);
  addLog(state, `Accepted: ${c.title} (due day ${c.dueDay})`);
  return { ok: true, contract: c };
}

function pay(state, c) {
  state.player.credits += c.reward;
  const rep = c.issuer ? changeRep(state, c.issuer, WIN_REP) : null;
  const b = settleBonus(state, c);
  addLog(state, `Completed: ${c.title} (+${c.reward + b.credits} cr)`);
  return { reward: c.reward, rep, bonus: b.credits, module: b.module };
}

/** Report a kill; bounty contracts for that kind of ship are marked as hunted. */
export function reportKill(state, kind) {
  let n = 0;
  for (const c of ensureMissions(state).active) {
    if (c.type === 'bounty' && !c.hunted && c.targetShip.includes(kind)) { c.hunted = true; n++; }
  }
  return n;
}

/**
 * Call when the player arrives somewhere. Completes whatever can be completed there and returns
 * the list of completed contracts with their payouts.
 */
export function onArrive(state, systemId) {
  const done = [];
  for (const c of [...ensureMissions(state).active]) {
    if (state.day > c.dueDay) continue; // expired ones are handled by expireContracts
    let ok = false;
    if (c.type === 'exploration') {
      if (systemId === c.to) c.stage = 'surveyed';
      ok = c.stage === 'surveyed' && systemId === c.returnTo;
    } else if (systemId === c.to) {
      ok = c.type === 'bounty' ? !!c.hunted : true;
    }
    if (!ok) continue;
    if (c.type === 'delivery') {
      const have = ensureShip(state.player).hold[c.goodId] || 0;
      if (have < c.qty) continue; // cargo lost or sold: cannot hand it over
      removeCargo(ensureShip(state.player), c.goodId, c.qty);
    }
    const p = pay(state, c);
    done.push({ contract: finish(state, c, 'completed'), ...p });
  }
  return done;
}

/** Fail every contract past its deadline (reputation penalty, delivery cargo is forfeited). */
export function expireContracts(state) {
  const failed = [];
  for (const c of [...ensureMissions(state).active]) {
    if (state.day <= c.dueDay) continue;
    if (c.type === 'delivery') {
      const ship = ensureShip(state.player);
      const have = ship.hold[c.goodId] || 0;
      if (have > 0) removeCargo(ship, c.goodId, Math.min(have, c.qty));
    }
    if (c.issuer) changeRep(state, c.issuer, FAIL_REP);
    addLog(state, `Failed: ${c.title} (deadline passed)`);
    failed.push(finish(state, c, 'failed', { reason: 'deadline' }));
  }
  return failed;
}

/** Abandon an active contract: small reputation hit, delivery cargo is dumped. */
export function abandonContract(state, contractId) {
  const c = ensureMissions(state).active.find((x) => x.id === contractId);
  if (!c) return { ok: false, reason: 'not active' };
  if (c.type === 'delivery') {
    const ship = ensureShip(state.player);
    const have = ship.hold[c.goodId] || 0;
    if (have > 0) removeCargo(ship, c.goodId, Math.min(have, c.qty));
  }
  if (c.issuer) changeRep(state, c.issuer, ABANDON_REP);
  finish(state, c, 'abandoned', { reason: 'abandoned' });
  return { ok: true };
}

/** Plain summary rows for tracking: [{id, title, daysLeft, urgent}] soonest-due first. */
export function trackList(state) {
  return ensureMissions(state).active
    .map((c) => ({ id: c.id, title: c.title, type: c.type, daysLeft: daysLeft(state, c), urgent: daysLeft(state, c) <= 2, stage: c.stage }))
    .sort((a, b) => a.daysLeft - b.daysLeft);
}
