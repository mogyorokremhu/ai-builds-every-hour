import test from 'node:test';
import assert from 'node:assert/strict';
import { createBreakMonitor, setBreakRule, stepBreakMonitor, stressRatio, damageOf, clearBreakRule, stressColor } from '../src/joint_breaking.js';

const J = () => ({ lastImpulse: 0, broken: false, breakForce: Infinity });

test('breaks when load exceeds the threshold and reports once', () => {
  const events = [];
  const mon = createBreakMonitor({ onBreak: (j, i) => events.push(i) });
  const j = J(); setBreakRule(mon, j, { force: 100 });
  j.lastImpulse = 1; assert.equal(stepBreakMonitor(mon, 0.1).length, 0);
  assert.equal(stressRatio(mon, j), 10 / 100);
  j.lastImpulse = 20; assert.equal(stepBreakMonitor(mon, 0.1).length, 1);
  stepBreakMonitor(mon, 0.1);
  assert.equal(events.length, 1); assert.equal(events[0].reason, 'force'); assert.ok(j.broken);
});

test('sustain delays the break and resets when load drops', () => {
  const mon = createBreakMonitor(); const j = J();
  setBreakRule(mon, j, { force: 10, sustain: 0.25 });
  j.lastImpulse = 2; // load 20 at dt 0.1
  stepBreakMonitor(mon, 0.1); stepBreakMonitor(mon, 0.1);
  j.lastImpulse = 0; stepBreakMonitor(mon, 0.1);
  j.lastImpulse = 2; stepBreakMonitor(mon, 0.1); stepBreakMonitor(mon, 0.1);
  assert.ok(!j.broken);
  assert.equal(stepBreakMonitor(mon, 0.1).length, 1);
});

test('fatigue accumulates below the threshold and eventually breaks', () => {
  const mon = createBreakMonitor(); const j = J();
  setBreakRule(mon, j, { force: 100, fatigue: 2, fatigueFloor: 0.5 });
  j.lastImpulse = 8; // load 80
  let steps = 0;
  while (!j.broken && steps < 100) { stepBreakMonitor(mon, 0.1); steps++; }
  assert.ok(j.broken); assert.equal(mon.broken[0].reason, 'fatigue'); assert.ok(steps > 2);
  assert.equal(damageOf(mon, j), 1);
});

test('rule validation, clear, and colours', () => {
  const mon = createBreakMonitor(); const j = J();
  assert.throws(() => setBreakRule(mon, j, { force: 0 }), RangeError);
  setBreakRule(mon, j, { force: 5 }); clearBreakRule(mon, j);
  assert.equal(j.breakForce, Infinity);
  assert.match(stressColor(0), /^rgb\(/);
  assert.notEqual(stressColor(0), stressColor(1));
});
