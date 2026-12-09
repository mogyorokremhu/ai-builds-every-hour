import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame } from '../src/core/state.js';
import { boardFor, boardSize } from '../src/missions/board.js';
import { TYPE_RULES, DIFFICULTY_MULT, CONTRACT_TYPES, rewardFor } from '../src/missions/contracts.js';
import { ensureShip } from '../src/ship/overview.js';
import { acceptContract, abandonContract } from '../src/missions/journal.js';
import { journalView, deadlineLabel } from '../src/ui/journal.js';

const stationSystems = (s) => s.galaxy.systems.filter((x) => x.stations.length);

test('generated contracts are solvable and rewards stay in range', () => {
  for (const seed of ['jv1', 'jv2', 'jv3']) {
    const s = newGame(seed);
    let seen = 0;
    for (const sys of stationSystems(s)) {
      for (const day of [1, 11, 21]) {
        const board = boardFor(s, sys.id, day);
        assert.ok(board.length <= boardSize(sys));
        for (const c of board) {
          seen++;
          const r = TYPE_RULES[c.type];
          assert.ok(CONTRACT_TYPES.includes(c.type));
          assert.ok(c.jumps >= r.minJumps && c.jumps <= r.maxJumps, 'jump range');
          assert.notEqual(c.to, c.from);
          assert.ok(c.deadline >= Math.max(3, c.travelDays), 'deadline allows the fastest route');
          const lo = Math.round((r.base + r.perJump * c.jumps) * 1 / 5) * 5;
          const hi = Math.round((r.base + r.perJump * c.jumps) * DIFFICULTY_MULT.deadly / 5) * 5;
          assert.ok(c.reward >= lo && c.reward <= hi, `reward ${c.reward} in ${lo}..${hi}`);
          assert.equal(c.reward, rewardFor(c.type, c.jumps, c.difficulty));
        }
      }
    }
    assert.ok(seen > 0);
  }
});

test('deadline labels', () => {
  assert.equal(deadlineLabel(3), '3d left');
  assert.equal(deadlineLabel(0), 'due today');
  assert.equal(deadlineLabel(-2), 'overdue by 2d');
});

test('journal view lists accepted contracts soonest first and abandon removes them', () => {
  const s = newGame('jv4'); ensureShip(s.player);
  const sys = stationSystems(s).find((x) => boardFor(s, x.id).some((c) => c.type !== 'delivery'));
  s.player.location = sys.id;
  const picks = boardFor(s, sys.id).filter((c) => c.type !== 'delivery').slice(0, 2);
  for (const c of picks) assert.ok(acceptContract(s, c.id).ok);
  const v = journalView(s);
  assert.equal(v.active.length, picks.length);
  assert.equal(v.slots, `${picks.length}/5`);
  assert.ok(v.active.every((c, i, a) => i === 0 || a[i - 1].daysLeft <= c.daysLeft));
  abandonContract(s, picks[0].id);
  const v2 = journalView(s);
  assert.equal(v2.active.length, picks.length - 1);
  assert.equal(v2.history[0].status, 'abandoned');
});
