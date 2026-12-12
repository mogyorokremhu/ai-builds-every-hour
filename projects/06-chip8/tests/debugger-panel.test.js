import { test } from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { Debugger } from '../src/debugger.js';
import { parseAddress, disasmRows, panelModel, renderPanelText } from '../src/debugger-panel.js';

const rom = () => { const m = new Machine(); m.loadRom(new Uint8Array([0x60, 0x05, 0x61, 0x07, 0x80, 0x14, 0x12, 0x00])); return m; };

test('parseAddress accepts hex forms and rejects junk', () => {
  assert.equal(parseAddress('200'), 0x200);
  assert.equal(parseAddress('0x2A4'), 0x2a4);
  assert.equal(parseAddress('#fff'), 0xfff);
  assert.equal(parseAddress('1000'), null);
  assert.equal(parseAddress('zz'), null);
});

test('disasmRows marks PC and breakpoints', () => {
  const m = rom(); const d = new Debugger(m);
  d.addBreakpoint(0x204);
  const rows = disasmRows(m, d, 0, 3);
  assert.equal(rows[0].current, true);
  assert.equal(rows[0].addr, 0x200);
  assert.equal(rows[2].breakpoint, true);
  assert.equal(rows[0].breakpoint, false);
});

test('panelModel reflects state after stepping', () => {
  const m = rom(); const d = new Debugger(m);
  d.step(); d.step(); d.step();
  const model = panelModel(m, d);
  assert.equal(model.registers[0].value, '0C');
  assert.equal(model.specials.PC, '206');
  assert.equal(model.registers.length, 16);
});

test('renderPanelText shows registers, markers and memory dump', () => {
  const m = rom(); const d = new Debugger(m);
  d.addBreakpoint(0x200);
  const text = renderPanelText(panelModel(m, d, { memStart: 0x200, memLength: 16 }));
  assert.match(text, /V0=00/);
  assert.match(text, /\*> 200: 6005/);
  assert.match(text, /stack: \(empty\)/);
  assert.match(text, /200 {2}60 05 61 07/);
});
