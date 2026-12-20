# Roadmap (FIXED: 20 phases, never extend)

## Phase 1 — Machine state
- [x] Memory, built-in font and ROM loading
- [x] Registers, stack, program counter, index register
- [x] Opcode decoder (nibbles, nnn, kk, x, y)
- [x] Fetch/decode/execute loop skeleton
- [x] Flow opcodes: 00EE, 1nnn, 2nnn
- [x] Tests for memory, decoder and flow

## Phase 2 — Core instructions
- [x] Skip opcodes 3xkk, 4xkk, 5xy0, 9xy0
- [x] Load/add opcodes 6xkk, 7xkk, Annn, Bnnn
- [x] ALU opcodes 8xy0–8xyE with VF flags
- [x] Cxkk random with injectable RNG
- [x] Fx33/Fx55/Fx65 and Fx1E memory opcodes
- [x] Opcode-by-opcode tests

## Phase 3 — Display
- [x] 64x32 frame buffer and 00E0 clear
- [x] Dxyn sprite draw with XOR and collision flag
- [x] Wrapping versus clipping quirk
- [x] Fx29 font sprite lookup
- [x] ASCII renderer for terminals
- [x] Display tests

## Phase 4 — Input, timers and sound
- [x] 16-key keypad state
- [x] Ex9E / ExA1 key skips
- [x] Fx0A wait-for-key
- [x] Delay and sound timers at 60 Hz
- [x] Beeper abstraction (square-wave Web Audio plus a silent stub)
- [x] Timing and input tests

## Phase 5 — Quirks and compatibility
- [x] Quirk flags (shift, load/store increment, jump with offset)
- [x] Quirk presets for COSMAC VIP, SUPER-CHIP and modern
- [x] Display-wait quirk
- [x] Test-ROM runner harness
- [x] Known opcode test ROM expectations
- [x] Quirk tests

## Phase 6 — Assembler
- [x] Tokenizer and mnemonic table
- [x] Two-pass label resolution
- [x] Directives: db, dw, org, equ
- [x] Error messages with line numbers
- [x] Assemble-to-bytes API and CLI
- [x] Assembler tests

## Phase 7 — Disassembler and debugger
- [x] Disassembler for every opcode
- [x] Breakpoints and single-step
- [x] Register and memory inspector
- [x] Watchpoints on registers and addresses
- [x] Execution trace ring buffer
- [x] Debugger tests

## Phase 8 — Browser front-end
- [x] Canvas renderer and index.html
- [x] Keyboard mapping and on-screen keypad
- [x] ROM picker and drag-and-drop load
- [x] Speed, pause and step controls
- [x] Debugger panel
- [x] Front-end smoke tests

## Phase 9 — Homebrew ROMs
- [x] Bouncing ball demo (assembly)
- [x] Pong clone
- [x] Snake
- [x] Lights-out puzzle
- [x] Hex-digit clock using timers
- [x] ROM build script and golden-frame tests

## Phase 10 — Save states and tooling
- [x] Save states (serialize and restore the whole machine)
- [x] Instruction-per-second benchmark
- [x] Rewind buffer
- [x] Screenshot and animated-frame export
- [x] ROM metadata database (title, author, recommended quirks)
- [x] Tooling tests

## Phase 11 — SUPER-CHIP
- [x] 128x64 high-resolution mode (00FF / 00FE)
- [x] Scroll opcodes 00Cn, 00FB, 00FC
- [x] 00FD exit and 16x16 sprites
- [x] Big font Fx30
- [x] Fx75 / Fx85 persistent flag registers
- [x] SUPER-CHIP tests

## Phase 12 — XO-CHIP
- [x] Bitplane selection Fn01 and two-plane drawing
- [x] Register-range opcodes 5xy2 / 5xy3
- [x] F000 long index load
- [x] Audio pattern buffer and pitch (Fx3A)
- [x] Four-colour palette rendering
- [x] XO-CHIP tests

## Phase 13 — Assembler v2
- [ ] Expression evaluator (arithmetic in operands)
- [ ] Macros with parameters
- [ ] Conditional assembly (if / else / endif)
- [ ] Include files and simple modules
- [ ] Listing and symbol-table output
- [ ] Assembler v2 tests

## Phase 14 — Analysis tools
- [ ] Control-flow graph from a ROM
- [ ] Label inference for the disassembler
- [ ] Code versus data separation
- [ ] Sprite viewer for data regions
- [ ] Memory heat map of reads and writes
- [ ] Analysis tests

## Phase 15 — Debugger v2
- [ ] Conditional breakpoints (expressions)
- [ ] Expression watches in the panel
- [ ] Reverse stepping using the trace
- [ ] Call-stack view
- [ ] Scriptable debugger commands
- [ ] Debugger v2 tests

## Phase 16 — Compatibility lab
- [ ] Community-style test-ROM suite runner
- [ ] Automatic quirk detection per ROM
- [ ] Per-ROM config profiles
- [ ] Compatibility report page
- [ ] Random-opcode fuzzer
- [ ] Lab tests

## Phase 17 — More homebrew ROMs
- [ ] Breakout
- [ ] Tetris-style falling blocks
- [ ] Maze generator
- [ ] Game of Life
- [ ] Chip tune player demo
- [ ] Golden-frame tests for the new ROMs

## Phase 18 — Front-end polish
- [ ] Colour themes and palettes
- [ ] CRT scanline / glow effect
- [ ] Touch controls for phones
- [ ] Settings persistence (in memory fallback)
- [ ] ROM library browser UI
- [ ] Front-end polish smoke tests

## Phase 19 — Performance and reliability
- [ ] Basic-block decode cache
- [ ] Benchmark suite with reports
- [ ] Property-based tests for the ALU
- [ ] Deterministic input recording and replay
- [ ] Headless CLI runner
- [ ] Reliability tests

## Phase 20 — Wrap-up
- [ ] Full test pass and fixes
- [ ] Example session script
- [ ] Architecture guide
- [ ] User docs
- [ ] Release notes
- [ ] Final README
