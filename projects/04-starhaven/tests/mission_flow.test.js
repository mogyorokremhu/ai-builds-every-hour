import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame } from '../src/core/state.js';
import { boardFor } from '../src/missions/board.js';
import { passDays } from '../src/world/clock.js';
import { ensureShip } from '../src/ship/overview.js';
import { getRep } from '../src/factions/reputation.js';
import {
  acceptContract, canAccept, onArrive, expireContracts, abandonContract, reportKill,
  ensureMissions, trackList, MAX_ACTIVE, daysLeft,
} from '../src/missions/journal.js';

function setup(seed, type) {
  const s = newGame(seed);
  ensureShip(s.player);
  for (let d = 0; d < 400; d++) {
    for (const sys of s.galaxy.systems) {
      if (!sys.stations.length) continue;
      s.player.location = sys.id;
      const c = boardFor(s, sys.id).find((x) => (!type || x.type === type));
      if (c) return { s, c };
    }
    s.day += 10;
  }
  throw new Error('no contract found');
}

test('accepting moves a contract from the board to the journal with a due day', () => {
  const { s, c } = setup('mf1', 'courier');
  const r = acceptContract(s, c.id);
  assert.ok(r.ok);
  const m = ensureMissions(s);
  assert.equal(m.active.length, 1);
  assert.equal(m.active[0].dueDay, s.day + c.deadline);
  assert.equal(acceptContract(s, c.id).reason, 'already taken');
});

test('journal size is capped', () => {
  const s = newGame('mf2'); ensureShip(s.player);
  const m = ensureMissions(s);
  for (let i = 0; i < MAX_ACTIVE; i++) m.active.push({ id: `x${i}`, status: 'active', dueDay: 99, title: 't' });
  const sys = s.galaxy.systems.find((x) => x.stations.length);
  s.player.location = sys.id;
  const c = boardFor(s, sys.id)[0];
  if (c) assert.equal(canAccept(s, c.id).reason, 'journal full');
});

test('courier pays on arrival and raises reputation', () => {
  const { s, c } = setup('mf3', 'courier');
  acceptContract(s, c.id);
  const before = s.player.credits; const rep0 = getRep(s, c.issuer);
  assert.deepEqual(onArrive(s, s.player.location), []); // not at the destination yet
  const done = onArrive(s, c.to);
  assert.equal(done.length, 1);
  assert.equal(s.player.credits, before + c.reward);
  assert.ok(getRep(s, c.issuer) >= rep0);
  assert.equal(ensureMissions(s).history[0].status, 'completed');
});

test('delivery loads cargo and hands it over; missing cargo blocks completion', () => {
  const { s, c } = setup('mf4', 'delivery');
  const r = acceptContract(s, c.id);
  if (!r.ok) { assert.equal(r.reason, 'not enough cargo space'); return; }
  const ship = s.player.ship;
  assert.equal(ship.hold[c.goodId], c.qty);
  delete ship.hold[c.goodId];
  assert.equal(onArrive(s, c.to).length, 0);
  ship.hold[c.goodId] = c.qty;
  assert.equal(onArrive(s, c.to).length, 1);
  assert.equal(ship.hold[c.goodId], undefined);
});

test('bounty needs a matching kill; exploration needs the round trip', () => {
  const b = setup('mf5', 'bounty');
  acceptContract(b.s, b.c.id);
  assert.equal(onArrive(b.s, b.c.to).length, 0);
  assert.equal(reportKill(b.s, b.c.targetShip.split(' ').pop()), 1);
  assert.equal(onArrive(b.s, b.c.to).length, 1);
  const e = setup('mf6', 'exploration');
  acceptContract(e.s, e.c.id);
  assert.equal(onArrive(e.s, e.c.to).length, 0);
  assert.equal(ensureMissions(e.s).active[0].stage, 'surveyed');
  assert.equal(onArrive(e.s, e.c.from).length, 1);
});

test('deadline passing via passDays fails the contract and costs reputation', () => {
  const { s, c } = setup('mf7', 'courier');
  acceptContract(s, c.id);
  const rep0 = getRep(s, c.issuer);
  const due = ensureMissions(s).active[0].dueDay;
  assert.ok(daysLeft(s, ensureMissions(s).active[0]) === c.deadline);
  let left = due - s.day + 1;
  while (left > 0) { const n = Math.min(left, 30); const sum = passDays(s, n); left -= n; if (ensureMissions(s).active.length === 0) { assert.equal(sum.expiredContracts.length, 1); break; } }
  assert.equal(ensureMissions(s).history[0].status, 'failed');
  assert.ok(getRep(s, c.issuer) < rep0 || rep0 === -100);
  assert.deepEqual(expireContracts(s), []);
});

test('abandon removes the contract; track list sorts by urgency', () => {
  const { s, c } = setup('mf8', 'courier');
  acceptContract(s, c.id);
  const m = ensureMissions(s);
  m.active.push({ id: 'z', title: 'soon', type: 'courier', dueDay: s.day + 1, status: 'active' });
  const t = trackList(s);
  assert.equal(t[0].id, 'z'); assert.ok(t[0].urgent);
  assert.ok(abandonContract(s, c.id).ok);
  assert.equal(abandonContract(s, c.id).ok, false);
});
