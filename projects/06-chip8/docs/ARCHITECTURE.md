# Chip8 architecture guide

How the emulator is put together, from the bottom up. Everything is plain ES modules with no build step
and no dependencies; every module except the browser entry (`src/app.js`) runs under Node.

## 1. The core: `Machine`

`src/machine.js` owns the whole virtual computer:

| Part | Module | Notes |
| --- | --- | --- |
| 4 KB memory, fonts | `memory.js` | small font + SUPER-CHIP big font, ROM loading at 0x200 |
| Registers, stack, PC | `cpu-state.js` | V0-VF, I, 16-deep stack |
| Frame buffer | `display.js` | 64x32, SUPER-CHIP 128x64 hires, XOR sprites, optional wrap |
| Keypad | `keypad.js` | 16-key mask |
| Timers | `timers.js` | 60 Hz delay and sound, driven by `advanceTime(ms)` |
| XO-CHIP audio | `audio-pattern.js` | pattern buffer + pitch |
| Quirks | `quirks.js` | presets `default`, `cosmac`, `superchip`, `modern` plus per-flag overrides |

The cycle is **fetch -> decode -> dispatch**. `fetch()` reads a word and advances PC; `decode()`
(`decoder.js`) turns the word into `{name, x, y, n, nn, nnn, ...}`; `handlers[d.name](machine, d)`
executes it. An unknown mnemonic throws `UnknownOpcodeError` with PC rewound to the offending word.

### Instruction handlers (`src/ops/`)
Each file exports a table `{ MNEMONIC: (m, d) => void }` for one family (flow, skip, load, alu, random,
memory-ops, display-ops, input-ops, timer-ops, flag-ops, range-ops, long-load, audio-ops). The constructor
installs them all; `new Machine({ ops: [table] })` merges extra tables on top, which is how tests and
experiments override a single opcode. Quirk-dependent behaviour reads `m.quirks` inside the handler.

## 2. Time and determinism

The machine never reads the wall clock. Frontends call `run(count)` for CPU cycles and `advanceTime(ms)`
for timers. Randomness comes from an injected `rng` (default `seededRng(0xc8)`). Because of this,
the same ROM + quirks + key script always produces the same state, which the following rely on:

- `input-replay.js` records key-mask changes per frame and verifies a replay with `stateHash()` (FNV-1a).
- `savestate.js` serialises the full machine to JSON-safe hex (`SAVE_VERSION`); restore validates every field.
- `rewind.js` keeps a ring of save states so the player can step backwards.
- `fuzzer.js` and the reliability tests use seeded random programs.

## 3. Running ROMs

- `rom-loader.js` + `rom-db.js`: built-in ROM registry, metadata, content-based identification.
- `rom-runner.js`: headless `runRom()` (halt / until / limit / error, scripted keys).
- `headless-cli.js` -> `scripts/headless.js`: CLI front-end (ASCII screen, state hash, save, record/replay).
- `suite.js` + `test-roms.js`: self-checking ROMs run under every quirk preset.
- `decode-cache.js`: optional basic-block cache. Blocks remember the words they were built from and are
  re-verified on entry, so self-modifying code, save-state restore and rewind never see stale code.
- `benchmark.js`, `bench-suite.js`: throughput measurement.

## 4. Tooling layers

- **Assembler** (`src/asm/`): tokenizer -> expression evaluator -> mnemonics -> two-pass assembler, with macros,
  conditional assembly, includes, diagnostics with line/column, and listing output.
- **Disassembler** (`disasm.js`) and **analysis** (`src/analysis/`): control-flow graph, code/data split,
  label inference, heatmaps, sprite view.
- **Debugger** (`debugger.js`): breakpoints, conditions (`debugger-expr.js`), watchpoints, trace buffer,
  reverse stepping, scripting (`debug-script.js`), call stack view. `debugger-panel.js` is its browser UI.
- **Inspector** (`inspector.js`): register/memory dumps and diffs, shared by CLI and UI.

## 5. Output and the browser

- Renderers: `canvas-renderer.js` (canvas), `ascii.js` (text), `export.js` (PNG and GIF encoders), `crt.js` (effect).
- Input: `key-map.js` (keyboard), `touch.js` (on-screen pads), `keypad.js` (the machine side).
- `settings.js`, `themes.js`, `palette.js`: persisted options and colours.
- `app.js` wires Machine + renderer + keyboard + run controls (`run-controls.js`) + debugger panel.
  `index.html` is the player, `library.html` the ROM library, `compat.html` the compatibility report.

## 6. Content

`src/homebrew/` holds ROMs written in the project's own assembler (bounce, lightsout, clock, tune, pong,
snake, breakout, life, maze, blocks). `scripts/build-roms.js` assembles them into `roms/manifest.json`.

## 7. Quality gates

- `node --test "tests/*.test.js"` - one test file per module plus reliability and health tests.
- `scripts/check-all.js` (`src/health-check.js`): imports every browser-free module, runs every built-in ROM
  headlessly, runs the self-checking ROMs and ROM-db validator, and checks the roadmap is still 20 phases.

## 8. Design rules

1. Keep the machine deterministic: inject time and randomness, never read them.
2. Add behaviour by installing a handler table or a quirk flag, not by branching in `step()`.
3. Anything that bypasses `Memory.write` (loads, restores) must work with the decode cache's re-verification.
4. Tools take a `Machine` as a parameter; they never create global state.
