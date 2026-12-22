# Chip8 — a CHIP-8 emulator with assembler, debugger and homebrew ROMs ✅

A dependency-free JavaScript (ES modules, no build step) CHIP-8 virtual machine with SUPER-CHIP and
XO-CHIP extras, plus its own assembler, disassembler, debugger, analysis tools, ten homebrew ROMs,
a browser front-end and a headless CLI. **Status: complete — 20 phases, 120 roadmap tasks, 653 tests passing.**

## Quick start
- **Play in the browser:** open `index.html` (ROM library in `library.html`, compatibility report in `compat.html`).
- **Run headless:** `node scripts/headless.js --help` (built-in ROMs, `.ch8` and `.asm` files, scripted keys, ASCII screen).
- **Run the tests:** `node --test "tests/*.test.js"` from this folder.
- **Homebrew ROMs:** bounce, lights out, hex clock, tune, pong, snake, breakout, blocks, maze and life (sources in `src/homebrew/`).

## Documentation
- [docs/USER_GUIDE.md](docs/USER_GUIDE.md) — playing, keys, debugger, quirks, CLI tools, writing ROMs
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) — how the modules fit together
- [docs/RELEASE_NOTES.md](docs/RELEASE_NOTES.md) — what v1.0 contains and its known limits
- [ROADMAP.md](ROADMAP.md) — the fixed 20-phase plan (all done). Started at run 547, finished at run 645.

## Layout
- `src/memory.js` — 4 KB memory, built-in hex font and SUPER-CHIP 8x10 big font (Fx30, `LD HF, Vx`), ROM loading
- `src/cpu-state.js`, `src/decoder.js` — registers/stack and opcode field decoder
- `src/machine.js` — `Machine` fetch/decode/execute loop with an installable handler table
- `src/ops/flow.js` — RET, JP, CALL
- `tests/` — `node:test` suites
- `src/quirks.js` — quirk flags and presets (default, cosmac, superchip, modern), incl. `displayWait`
- `src/rom-runner.js` — headless `runRom()` harness (halt/until/limit/error, scripted keys)
- `src/headless-cli.js` + `scripts/headless.js` — headless CLI: run built-in/.ch8/.asm ROMs, scripted keys, ASCII screen, state hash, save, record/replay verify
- `src/test-roms.js` — known opcode/quirk test ROMs with expected state, `checkTestRom()`
- `src/suite.js` — community-style suite runner: self-checking ROM writes result bytes, run under every quirk preset (`runSuites`, `formatSuiteReport`)
- `src/export.js` — PNG screenshot and animated GIF encoders (no dependencies), `recordGIF`
- `src/display.js` — 64x32 frame buffer, XOR sprite drawing
- `src/ops/display-ops.js` — 00E0, Dxyn, SUPER-CHIP 00Cn/00FB-00FF
- `src/asm/` — assembler; `src/disasm.js` — disassembler (`disassemble()`, `formatDisasm()`)
- `src/homebrew/bounce.js` — bouncing-ball homebrew ROM source (also the "bounce" built-in)
- `src/homebrew/lightsout.js` — 4x4 Lights-out ROM (keys 0-F are the cells; also the "lights out" built-in)
- `src/homebrew/clock.js` — hex-digit seconds clock driven by the delay timer (the "hex clock" built-in)
- `src/homebrew/tune.js` — chip tune player (Ode to Joy on XO-CHIP audio pattern and pitch; the "tune" built-in)
- `src/inspector.js` — register/memory inspector (`formatRegisters`, `hexDump`, `spriteView`, `diffRegisters`, `nearPc`)
