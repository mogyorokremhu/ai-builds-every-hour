import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame, moveTo, advanceDays, addLog, STATE_VERSION } from '../src/core/state.js';
import { saveGame, loadGame, deserialize, serialize, MemoryStorage, deleteSave } from '../src/core/save.js';

test('newGame is deterministic and starts at a visited system', () => {
  const a = newGame('abc'), b = newGame('abc');
  assert.deepEqual(a, b);
  assert.equal(a.version, STATE_VERSION);
  assert.deepEqual(a.player.visited, [a.player.location]);
});

test('save round-trip preserves state exactly', () => {
  const s = newGame('rt');
  moveTo(s, 3); advanceDays(s, 4); addLog(s, 'hello');
  const store = new MemoryStorage();
  assert.equal(loadGame(store), null);
  assert.ok(saveGame(s, store));
  assert.deepEqual(loadGame(store), s);
  deleteSave(store);
  assert.equal(loadGame(store), null);
});

test('bad saves are rejected', () => {
  assert.throws(() => deserialize('{nope'), /JSON/);
  assert.throws(() => deserialize('{}'), /version/);
  assert.throws(() => deserialize(JSON.stringify({ version: 99 })), /newer/);
  const s = newGame('x'); delete s.player;
  assert.throws(() => deserialize(serialize(s)), /missing/);
});

test('log is capped and moveTo validates', () => {
  const s = newGame('cap');
  for (let i = 0; i < 120; i++) addLog(s, String(i));
  assert.equal(s.log.length, 100);
  assert.throws(() => moveTo(s, 9999));
});
