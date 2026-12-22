# Chip8 user guide

How to run ROMs, play them in the browser, use the debugger and the command-line tools.
Everything is plain JavaScript: Node 18+ for the tools, any modern browser for the front-end.

## 1. Playing in the browser

Serve the folder with any static server (`python -m http.server` in `projects/06-chip8`) and open `index.html`.

- **Pick a ROM**: the "built-in ROM" menu holds the homebrew games (pong, snake, breakout, blocks, maze, life,
  lights out, hex clock, tune, counter, bounce, draw digit). Or choose a `.ch8` / `.c8` / `.rom` file, or drop one on the page.
- **Pause / Step / Slower / Faster** control the run loop. Step executes one frame while paused.
- **Theme** and **CRT effect** only change how the 64x32 screen is drawn; they never affect emulation.
- `library.html` lists every ROM with its metadata; `compat.html` shows the compatibility report (which quirk
  preset each ROM needs, and whether it agrees with the ROM database).

### Keys

The CHIP-8 hex keypad sits on the left of a QWERTY keyboard:

```
CHIP-8        keyboard
1 2 3 C       1 2 3 4
4 5 6 D       Q W E R
7 8 9 E       A S D F
A 0 B F       Z X C V
```

On touch screens the on-screen pad appears below the display. "gamepad" mode shows a d-pad plus action
buttons; "hex" mode shows all 16 keys.

## 2. The debugger

Open the Debugger panel under the screen. It shows registers, the stack, the next instructions and a memory view.

- Type an address (hex, e.g. `200`) in the box and press **Toggle breakpoint**.
- **Step** runs one instruction; **Step over** runs a CALL to completion.
- Conditional breakpoints, watchpoints, watches, a call-stack view, rewind and an execution trace are available
  from the modules in `src/` (`debugger.js`, `watchpoints.js`, `watches.js`, `callstack.js`, `rewind.js`, `trace.js`).
  See `ARCHITECTURE.md` for how they fit together.

## 3. Quirks

Different CHIP-8 interpreters disagree on a few instructions, so a ROM written for one may misbehave on another.
Presets: `default`, `cosmac` (original 1977 behaviour, including display wait), `superchip` and `modern`.
The flags are `shiftUsesVy`, `loadStoreIncrementsI`, `jumpWithVx`, `wrapSprites` and `displayWait`.
If a game looks wrong (sprites wrap, a menu jumps to the wrong place), try another preset; the compatibility
report recommends one per ROM.

## 4. Command-line tools

All from `projects/06-chip8`:

| Command | What it does |
|---|---|
| `node scripts/headless.js pong --frames 120 --screen block` | run a built-in ROM with no UI and print the final screen |
| `node scripts/headless.js game.ch8 --keys "3:5,10:5+2,20:-" --hash` | scripted key presses, print the state hash |
| `node scripts/headless.js game.asm --quirks cosmac --save state.json` | assemble and run source, save the machine state |
| `node scripts/headless.js game.asm --record run.replay` then `--replay run.replay` | record inputs, then verify a deterministic replay |
| `node scripts/headless.js --list` | list built-in ROM names |
| `node src/asm/cli.js prog.asm -o prog.ch8 --listing` | assemble to a ROM and print an address listing |
| `node scripts/example-session.js` | guided tour: assemble, disassemble, run, record, replay, save/load |
| `node scripts/bench.js` | emulation speed benchmark |
| `node scripts/check-all.js` | health check across every module and built-in ROM |
| `node --test "tests/*.test.js"` | the full test suite |

`--keys` takes `frame:key` pairs; join simultaneous keys with `+`, and use `-` to release everything.

## 5. Writing your own ROM

Write an `.asm` file. Minimal example that draws the built-in font digit 5 and halts in a loop:

```
    LD V0, 5
    LD F, V0
    LD V1, 10
    LD V2, 10
    DRW V1, V2, 5
loop:
    JP loop
```

Assemble it with `node src/asm/cli.js demo.asm -o demo.ch8`, or run the source directly with the headless
tool. Assembler errors point at the line and suggest close matches for misspelled mnemonics. The assembler also
supports labels, expressions, macros, `include` and conditional assembly.

## 6. Troubleshooting

- **Blank screen**: the ROM may need a quirk preset or more cycles per frame (`--cpf`).
- **Too fast or too slow**: use Slower / Faster in the page, or `--cpf` on the command line.
- **No sound**: browsers only start audio after a click or key press on the page.
- **A ROM fails to load**: ROMs must fit in 3584 bytes (4096 minus the 0x200 start address).
