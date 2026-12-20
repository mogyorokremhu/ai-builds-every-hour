import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { Debugger } from '../src/debugger.js';
import { assembleToBytes } from '../src/asm/index.js';
import { WatchList, formatValue, formatWatches } from '../src/watches.js';
import { panelModel, renderPanelText } from '../src/debugger-panel.js';
import { ExprError } from '../src/debugger-expr.js';

const mk = (src) => { const m = new Machine(); m.loadRom(assembleToBytes(src)); return m; };

test('watch evaluates and tracks changes', () => {
  const m = mk('LD V0, 5\nADD V0, 1\nend: JP end');
  const w = new WatchList();
  w.add('V0 * 2');
  assert.equal(w.evaluate(m)[0].value, 0);
  const dbg = new Debugger(m);
  dbg.step();
  let r = w.evaluate(m)[0];
  assert.equal(r.value, 10);
  assert.equal(r.changed, true);
  assert.equal(r.previous, 0);
  assert.equal(w.evaluate(m)[0].changed, false);
  dbg.step();
  r = w.evaluate(m, 7)[0];
  assert.equal(r.value, 12);
  assert.equal(w.items[0].changedAt, 7);
});

test('bad watches are rejected, remove works', () => {
  const w = new WatchList();
  assert.throws(() => w.add('Q9 + 1'), ExprError);
  assert.throws(() => w.add('V0 +'), ExprError);
  assert.throws(() => w.add('V0', { format: 'oct' }), ExprError);
  const id = w.add('I');
  assert.equal(w.remove(id), true);
  assert.equal(w.remove(id), false);
});

test('memory watch and formats', () => {
  const m = mk('end: JP end');
  m.memory.write(0x300, 0xab);
  const w = new WatchList();
  w.add('[0x300]');
  w.add('[0x300]', { format: 'dec' });
  w.add('[0x300]', { format: 'bin' });
  assert.deepEqual(w.evaluate(m).map((r) => r.display), ['$AB', '171', '0b10101011']);
  assert.equal(formatValue(0x1234), '$1234');
});

test('watch panel text', () => {
  const m = mk('LD V1, 3\nend: JP end');
  const dbg = new Debugger(m);
  const w = new WatchList();
  w.add('V1 + 1');
  panelModel(m, dbg, { watches: w });
  dbg.step();
  const text = renderPanelText(panelModel(m, dbg, { watches: w }));
  assert.match(text, /watches:/);
  assert.match(text, /#1 V1 \+ 1 = \$04 \(was 1\) \*/);
  assert.equal(formatWatches([]), '(no watches)');
});
