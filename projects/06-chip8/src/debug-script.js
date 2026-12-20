// Scriptable debugger commands: run a small line-based script against a Debugger.
// Commands: break, delete, watch, unwatch, print, set, step, over, back, run, until, regs, stack, echo.
import { evaluateExpr, parse, ExprError } from './debugger-expr.js';
import { WatchList, formatValue, formatWatches } from './watches.js';
import { parseAddress } from './debugger-panel.js';
import { callFrames, formatCallStack } from './callstack.js';

export class ScriptError extends Error {
  constructor(message, line) {
    super(`line ${line}: ${message}`);
    this.line = line;
  }
}

const hex = (n, w) => n.toString(16).toUpperCase().padStart(w, '0');

/** Split a script into `{ line, cmd, args, rest }` records; `;` and `#` start comments. */
export function parseScript(text) {
  const out = [];
  String(text).split(/\r?\n/).forEach((raw, i) => {
    const stripped = raw.replace(/(^|\s);.*$/, '').replace(/^\s*#.*$/, '').trim();
    if (!stripped) return;
    const m = /^(\S+)\s*(.*)$/.exec(stripped);
    out.push({ line: i + 1, cmd: m[1].toLowerCase(), rest: m[2], args: m[2] ? m[2].split(/\s+/) : [] });
  });
  return out;
}

/**
 * Execute script text against `dbg`. Returns `{ output: string[], error: ScriptError|null, executed }`.
 * Execution stops at the first error unless `keepGoing` is set.
 * @param {import('./debugger.js').Debugger} dbg
 * @param {string} text
 * @param {{ symbols?: Record<string, number>, keepGoing?: boolean, watches?: WatchList }} [opts]
 */
export function runScript(dbg, text, { symbols = {}, keepGoing = false, watches = new WatchList() } = {}) {
  const m = dbg.machine;
  const cmds = parseScript(text);
  const output = [];
  let error = null;
  let executed = 0;
  const say = (s) => output.push(s);

  const addr = (token, line) => {
    const sym = symbols[token];
    const a = sym !== undefined ? sym : parseAddress(token);
    if (a === null || a === undefined) throw new ScriptError(`bad address '${token}'`, line);
    return a & 0xfff;
  };
  const count = (token, line, dflt = 1) => {
    if (token === undefined) return dflt;
    const n = Number(token);
    if (!Number.isInteger(n) || n < 1) throw new ScriptError(`bad count '${token}'`, line);
    return n;
  };
  const wrap = (fn, line) => {
    try { return fn(); } catch (e) {
      if (e instanceof ScriptError) throw e;
      if (e instanceof ExprError || e instanceof Error) throw new ScriptError(e.message, line);
      throw e;
    }
  };
  const stopLine = (r) => say(`stopped: ${r.reason} at ${hex(r.pc ?? m.cpu.pc, 3)}${r.ran !== undefined ? ` after ${r.ran}` : ''}`);

  // Reverse stepping must be journalling before the instructions it will undo.
  if (cmds.some((c) => c.cmd === 'back') && !dbg.reverse) dbg.enableReverse();

  for (const c of cmds) {
    try {
      executed++;
      switch (c.cmd) {
        case 'break': {
          if (!c.args.length) throw new ScriptError('usage: break ADDR [if EXPR]', c.line);
          const a = addr(c.args[0], c.line);
          const ifm = /^\S+\s+if\s+(.+)$/i.exec(c.rest);
          if (ifm) wrap(() => dbg.addConditionalBreakpoint(a, ifm[1]), c.line);
          else if (c.args.length > 1) throw new ScriptError("expected 'if EXPR' after the address", c.line);
          else dbg.addBreakpoint(a);
          say(`breakpoint at ${hex(a, 3)}${ifm ? ` if ${ifm[1]}` : ''}`);
          break;
        }
        case 'delete': {
          const a = addr(c.args[0] ?? '', c.line);
          say(dbg.removeBreakpoint(a) ? `deleted ${hex(a, 3)}` : `no breakpoint at ${hex(a, 3)}`);
          break;
        }
        case 'watch': {
          const fmt = ['hex', 'dec', 'bin'].includes(c.args[c.args.length - 1]) && c.args.length > 1 ? c.args.pop() : 'hex';
          const expr = c.args.join(' ');
          if (!expr) throw new ScriptError('usage: watch EXPR [hex|dec|bin]', c.line);
          const id = wrap(() => watches.add(expr, { format: fmt }), c.line);
          say(`watch #${id}: ${expr}`);
          break;
        }
        case 'unwatch': {
          const id = Number(c.args[0]);
          say(watches.remove(id) ? `removed watch #${id}` : `no watch #${c.args[0]}`);
          break;
        }
        case 'print': {
          if (!c.rest) throw new ScriptError('usage: print EXPR [dec|bin]', c.line);
          const last = c.args[c.args.length - 1];
          const fmt = ['dec', 'bin'].includes(last) && c.args.length > 1 ? c.args.pop() : 'hex';
          const expr = c.args.join(' ');
          const v = wrap(() => evaluateExpr(parse(expr), m), c.line);
          say(`${expr} = ${formatValue(v, fmt)}`);
          break;
        }
        case 'set': {
          const sm = /^(V[0-9A-F]|I|DT|ST|PC)\s*=\s*(.+)$/i.exec(c.rest);
          if (!sm) throw new ScriptError('usage: set REG = EXPR', c.line);
          const v = wrap(() => evaluateExpr(parse(sm[2]), m), c.line);
          const r = sm[1].toUpperCase();
          if (r === 'I') m.cpu.I = v & 0xfff;
          else if (r === 'PC') m.cpu.pc = v & 0xfff;
          else if (r === 'DT') m.timers.delay = v & 0xff;
          else if (r === 'ST') m.timers.sound = v & 0xff;
          else m.cpu.V[parseInt(r[1], 16)] = v & 0xff;
          say(`${r} = ${formatValue(r === 'I' || r === 'PC' ? v & 0xfff : v & 0xff)}`);
          break;
        }
        case 'step': {
          const n = count(c.args[0], c.line);
          let last;
          for (let i = 0; i < n; i++) { last = dbg.step(); say(`${hex(last.pc, 3)}: ${last.text}`); }
          break;
        }
        case 'over': {
          const r = dbg.stepOver();
          say(`${hex(r.pc, 3)}: ${r.text} -> pc ${hex(m.cpu.pc, 3)}`);
          break;
        }
        case 'back': {
          const k = dbg.stepBack(count(c.args[0], c.line));
          say(`undid ${k}, pc ${hex(m.cpu.pc, 3)}`);
          break;
        }
        case 'run': stopLine(dbg.run(count(c.args[0], c.line, 100000))); break;
        case 'until': {
          const lm = /^(.*?)(?:\s+limit\s+(\d+))?$/i.exec(c.rest);
          if (!lm[1]) throw new ScriptError('usage: until EXPR [limit N]', c.line);
          const ast = wrap(() => parse(lm[1]), c.line);
          const limit = lm[2] ? Number(lm[2]) : 100000;
          let ran = 0;
          while (ran < limit && !wrap(() => evaluateExpr(ast, m), c.line)) { dbg.step(); ran++; }
          say(ran >= limit ? `until: limit ${limit} reached at ${hex(m.cpu.pc, 3)}` : `until: true after ${ran} at ${hex(m.cpu.pc, 3)}`);
          break;
        }
        case 'regs': {
          const v = [...m.cpu.V].map((x, i) => `V${i.toString(16).toUpperCase()}=${hex(x, 2)}`).join(' ');
          say(`PC=${hex(m.cpu.pc, 3)} I=${hex(m.cpu.I, 3)} SP=${m.cpu.sp} ${v}`);
          break;
        }
        case 'stack': say(formatCallStack(callFrames(m, new Map(Object.entries(symbols).map(([k, a]) => [a, k]))))); break;
        case 'echo': say(c.rest); break;
        default: throw new ScriptError(`unknown command '${c.cmd}'`, c.line);
      }
    } catch (e) {
      const se = e instanceof ScriptError ? e : new ScriptError(e.message, c.line);
      error = error ?? se;
      say(`error: ${se.message}`);
      if (!keepGoing) break;
    }
  }
  if (watches.items.length) say(formatWatches(watches.evaluate(m)));
  return { output, error, executed };
}
