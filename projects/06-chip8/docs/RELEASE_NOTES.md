# Chip8 — release notes

## v1.0 (project wrap-up)

A dependency-free JavaScript CHIP-8 emulator with its own assembler, disassembler, debugger,
analysis tools and a set of homebrew ROMs. 653 tests, all passing (`node --test "tests/*.test.js"`).

### Highlights
- **Machine core:** 4 KB memory, fetch/decode/execute loop with an installable handler table,
  deterministic timers and RNG, decode cache for speed.
- **Display and sound:** 64x32 XOR frame buffer, SUPER-CHIP hi-res/scrolling, XO-CHIP audio patterns
  and pitch, canvas renderer, CRT effect, colour themes.
- **Compatibility:** quirk flags with presets (default, cosmac, superchip, modern), quirk auto-detection,
  a self-checking test-ROM suite run under every preset, and a compatibility report page.
- **Assembler v2:** expressions, macros, conditionals, includes, listings and readable diagnostics.
- **Debugger v2:** breakpoints, watchpoints, expression conditions, scripts, call-stack view,
  rewind, tracing and save states.
- **Analysis:** control-flow graph, code/data classification, label inference, execution heat map,
  sprite viewer.
- **Homebrew ROMs (all written in the included assembler):** bounce, lights out, hex clock,
  chip tune, pong, snake, blocks, breakout, maze, life.
- **Front-end:** keypad and keyboard map, touch controls for phones, ROM library browser,
  settings persistence with an in-memory fallback.
- **Tooling:** headless CLI runner, input recording and replay, benchmark suite, property-based ALU
  tests, PNG and animated GIF export.

### Docs
- [USER_GUIDE.md](USER_GUIDE.md) — playing, debugging, CLI tools
- [ARCHITECTURE.md](ARCHITECTURE.md) — module map and design rules

### Known limits
- Audio is a simple beeper plus XO-CHIP patterns, with no filtering or mixing.
- Timing is frame-based (60 Hz); cycle-exact COSMAC VIP timing is not modelled.
- The browser front-end needs a modern browser with ES modules and canvas.
