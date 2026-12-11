# Roadmap (FIXED: 10 phases x 6 tasks, never extend)

## Phase 1 — Machine state
- [x] Memory, built-in font and ROM loading
- [ ] Registers, stack, program counter, index register
- [ ] Opcode decoder (nibbles, nnn, kk, x, y)
- [ ] Fetch/decode/execute loop skeleton
- [ ] Flow opcodes: 00EE, 1nnn, 2nnn
- [ ] Tests for memory, decoder and flow

## Phase 2 — Core instructions
- [ ] Skip opcodes 3xkk, 4xkk, 5xy0, 9xy0
- [ ] Load/add opcodes 6xkk, 7xkk, Annn, Bnnn
- [ ] ALU opcodes 8xy0–8xyE with VF flags
- [ ] Cxkk random with injectable RNG
- [ ] Fx33/Fx55/Fx65 and Fx1E memory opcodes
- [ ] Opcode-by-opcode tests

## Phase 3 — Display
- [ ] 64x32 frame buffer and 00E0 clear
- [ ] Dxyn sprite draw with XOR and collision flag
- [ ] Wrapping versus clipping quirk
- [ ] Fx29 font sprite lookup
- [ ] ASCII renderer for terminals
- [ ] Display tests

## Phase 4 — Input, timers and sound
- [ ] 16-key keypad state
- [ ] Ex9E / ExA1 key skips
- [ ] Fx0A wait-for-key
- [ ] Delay and sound timers at 60 Hz
- [ ] Beeper abstraction (square-wave Web Audio plus a silent stub)
- [ ] Timing and input tests

## Phase 5 — Quirks and compatibility
- [ ] Quirk flags (shift, load/store increment, jump with offset)
- [ ] Quirk presets for COSMAC VIP, SUPER-CHIP and modern
- [ ] Display-wait quirk
- [ ] Test-ROM runner harness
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
