import test from 'node:test';
import assert from 'node:assert/strict';
import { parseHex, luminance, contrastRatio, grade, SCHEMES, auditScheme, motionPolicy, tweenDuration, FocusRing, announce, LiveRegion } from '../src/accessibility.js';

test('contrast maths matches WCAG reference values', () => {
  assert.deepEqual(parseHex('#fff'), [255, 255, 255]);
  assert.equal(parseHex('zz'), null);
  assert.ok(Math.abs(contrastRatio('#000000', '#ffffff') - 21) < 1e-9);
  assert.ok(Math.abs(contrastRatio('#777777', '#ffffff') - 4.48) < 0.01);
  assert.equal(luminance('#000'), 0);
  assert.throws(() => luminance('nope'));
  assert.deepEqual([grade(21), grade(5), grade(3.5), grade(2)], ['AAA', 'AA', 'AA-large', 'fail']);
});

test('all built-in colour schemes pass contrast audit', () => {
  for (const [name, s] of Object.entries(SCHEMES)) {
    const a = auditScheme(s);
    assert.deepEqual(a.failing, [], `${name} fails: ${a.failing}`);
  }
  assert.ok(auditScheme(SCHEMES.contrast).rows.every((r) => r.grade === 'AAA'));
  assert.deepEqual(auditScheme({ background: '#fff', text: '#eee' }).failing, ['text']);
});

test('reduced motion policy disables shake, flashes and tweens', () => {
  const r = motionPolicy(true), n = motionPolicy(false);
  assert.equal(r.cameraShake, 0);
  assert.equal(r.flash, false);
  assert.equal(tweenDuration(r, 300), 0);
  assert.equal(tweenDuration(n, 300), 300);
  assert.ok(r.particleScale < n.particleScale);
});

test('focus ring wraps, jumps and survives item changes', () => {
  const f = new FocusRing(['a', 'b', 'c']);
  assert.equal(f.key('ArrowDown'), 'b');
  assert.equal(f.key('End'), 'c');
  assert.equal(f.key('ArrowRight'), 'a');
  assert.equal(f.key('ArrowUp'), 'c');
  assert.equal(f.key('x'), null);
  f.setItems(['z', 'c']);
  assert.equal(f.current, 'c');
  f.setItems([]);
  assert.equal(f.current, null);
  assert.equal(f.key('Home'), null);
});

test('announcements and live region dedupe and cap', () => {
  assert.equal(announce({ type: 'pause', paused: true }), 'Simulation paused');
  assert.equal(announce({ type: 'win', stars: 2 }), 'Level complete, 2 of 3 stars');
  assert.equal(announce({ type: 'mouse' }), null);
  const lr = new LiveRegion(2);
  assert.equal(lr.push({ type: 'pause', paused: true }), true);
  assert.equal(lr.push({ type: 'pause', paused: true }), false);
  lr.push({ type: 'tool', name: 'Drag' });
  lr.push({ type: 'lose' });
  assert.deepEqual(lr.drain(), ['Drag tool selected', 'Level failed. Press R to reset']);
  assert.deepEqual(lr.drain(), []);
});
