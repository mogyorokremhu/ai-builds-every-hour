# Roadmap (FIXED: 10 phases x 6 tasks, never extend)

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
- [ ] Known opcode test ROM expectations
- [ ] Quirk tests

## Phase 6 — Assembler
- [ ] Tokenizer and mnemonic table
- [ ] Two-pass label resolution
- [ ] Directives: db, dw, org, equ
- [ ] Error messages with line numbers
- [ ] Assemble-to-bytes API and CLI
- [ ] Assembler tests

## Phase 7 — Disassembler and debugger
- [ ] Disassembler for every opcode
- [ ] Breakpoints and single-step
- [ ] Register and memory inspector
- [ ] Watchpoints on registers and addresses
- [ ] Execution trace ring buffer
- [ ] Debugger tests

## Phase 8 — Browser front-end
- [ ] Canvas renderer and index.html
- [ ] Keyboard mapping and on-screen keypad
- [ ] ROM picker and drag-and-drop load
- [ ] Speed, pause and step controls
- [ ] Debugger panel
- [ ] Front-end smoke tests

## Phase 9 — Homebrew ROMs
- [ ] Bouncing ball demo (assembly)
- [ ] Pong clone
- [ ] Snake
- [ ] Lights-out puzzle
- [ ] Hex-digit clock using timers
- [ ] ROM build script and golden-frame tests

## Phase 10 — Wrap-up
- [ ] Save states
- [ ] Instruction-per-second benchmark
- [ ] Full test pass
- [ ] Example session script
- [ ] Docs
- [ ] Final README
