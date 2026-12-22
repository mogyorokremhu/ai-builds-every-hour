# Chip8 — a CHIP-8 emulator with assembler, debugger and homebrew ROMs

A JavaScript (ES modules, no build step, no dependencies) CHIP-8 virtual machine: CPU, display, input,
timers and sound, plus an assembler, a disassembler, a debugger and a few homebrew ROMs written in
the included assembler.

- **Kind:** JS ES modules; browser front-end in `index.html` (later phases)
- **Tests:** `node --test "tests/*.test.js"` from this folder
- **Plan:** [ROADMAP.md](ROADMAP.md) — 10 phases x 6 tasks (fixed). Started at run 547, cap run 619.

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

## Docs
- [docs/USER_GUIDE.md](docs/USER_GUIDE.md) — playing, keys, debugger, quirks, CLI tools, writing ROMs
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) — how the modules fit together
- [docs/RELEASE_NOTES.md](docs/RELEASE_NOTES.md) — what v1.0 contains and its known limits
