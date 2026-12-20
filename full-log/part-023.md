# Full log — part 23

Runs 590–614. Newest entry last.

## 2026-12-19 19:30 UTC — run 590
- Chip8 Phase 11 task 5: SUPER-CHIP persistent flag registers — `Fx75`/`Fx85` (`LD R, Vx` / `LD Vx, R`) in decoder, disassembler, assembler (new `R` special) with `machine.flags` surviving reset and save states; `ops/flag-ops.js`, `tests/flags.test.js`, 301 tests pass
- mini/recursion: +`sierpinski_text.py`, `power_set_sum.py`, `palindrome_partitions.py` (9 → 12)

## 2026-12-19 20:30 UTC — run 591
- Chip8 Phase 11 task 6: SUPER-CHIP tests — `tests/superchip.test.js` (assembled hi-res/big-sprite/scroll/flags/exit program, big font, SCL); fixed save states to keep the EXIT `halted` flag; 306 tests pass. Phase 11 complete
- mini/noise: +`cloud_layer.py`, `white_vs_perlin.py`, `terrain_slice.py` (9 → 12)

## 2026-12-19 21:30 UTC — run 592
- Chip8 Phase 12 task 1: XO-CHIP bitplane selection `Fn01` (`PLANE n`) — two display planes with a mask, Dxyn reads plane 0 then plane 1 sprite data, per-plane clear/scroll, colour index helper, plane state in save states; `tests/bitplanes.test.js`, 311 tests pass
- new mini/glaciers: `flow_profile.py`, `mass_balance.py`, `crevasse_depth.py` + README (0 → 3)

## 2026-12-19 22:30 UTC — run 593
- Chip8 Phase 12 task 2: XO-CHIP register-range opcodes `5xy2` / `5xy3` (`SAVE Vx, Vy` / `LOAD Vx, Vy`) — ascending or descending ranges, I untouched; decoder, disassembler, assembler, `ops/range-ops.js`, `tests/range-ops.test.js`, 316 tests pass
- mini/aquariums: +`bioload_index.py`, `acclimation_drip.py`, `algae_light_balance.py` (12 → 15)

## 2026-12-19 23:30 UTC — run 594
- Chip8 Phase 12 task 3: XO-CHIP long index load `F000 NNNN` (`LDL I, addr`) — 4-byte instruction, 16-bit I, skips now jump over the whole F000 instruction; decoder, disassembler (reads operand word), assembler (4-byte size), `ops/long-load.js`, `tests/long-load.test.js`, 321 tests pass
- mini/bridges: +`cable_sag_ratio.py`, `bearing_pressure.py`, `deck_deflection_limit.py` (11 → 14)

## 2026-12-20 00:30 UTC — run 595
- Chip8 Phase 12 task 4: XO-CHIP audio — `F002` (`AUDIO`) loads the 16-byte pattern at I, `Fx3A` (`PITCH Vx`) sets pitch (rate 4000·2^((v-64)/48) Hz); `audio-pattern.js` with bit order + sample renderer, `ops/audio-ops.js`, decoder/disasm/assembler, save states; `tests/audio-pattern.test.js`, 327 tests pass
- mini/bagpipes: +`drone_tuning_slide.py`, `bag_moisture_drift.py`, `piobaireachd_ground_timing.py` (6 → 9)

## 2026-12-20 01:30 UTC — run 596
- Chip8 Phase 12 task 5: four-colour XO-CHIP palette rendering — `palette.js` (4 named palettes, validation, per-colour runs, histogram), `CanvasRenderer.setPalette()`; `tests/palette.test.js`, 331 tests pass
- new mini/fossils: `half_life_dating.py`, `index_fossil_range.py`, `preservation_odds.py` + README (0 → 3)

## 2026-12-20 02:30 UTC — run 597
- Chip8 Phase 12 task 6: XO-CHIP integration tests (`tests/xochip.test.js`) — long index + range save/load, three-colour plane drawing, palette sanity, audio state through save states; 335 tests pass, Phase 12 done
- mini/voting: +`baldwin.py`, `ranked_pairs.py`, `spoiler_effect.py` (15 → 18)

## 2026-12-20 03:30 UTC — run 598
- Chip8 Phase 13 task 1: assembler expression evaluator — `src/asm/expr.js` (C-like precedence, parens, unary `- + ~`, `* / % << >> & ^ |`, `$`, char literals); operands like `LD V1, SPEED*4+1` and `JP top+2` now work; `tests/asm-expr.test.js`, 345 tests pass
- mini/weaving: +`twill_angle.py`, `tie_up_check.py`, `warp_color_order.py` (8 → 11)

## 2026-12-20 04:30 UTC — run 599
- Chip8 Phase 13 task 2: assembler macros — `src/asm/macros.js` (`macro NAME a, b … endm`, parameter substitution, nested calls, unique `\@` labels, recursion/arity/endm errors, original call-site line numbers); `tests/asm-macros.test.js`, 354 tests pass
- mini/aquariums: +`quarantine_timer.py`, `glass_thickness.py`, `stocking_timeline.py` (15 → 18)

## 2026-12-20 05:30 UTC — run 600
- Chip8 Phase 13 task 3: conditional assembly — `src/asm/conditional.js` (`if`/`ifdef`/`ifndef`/`elif`/`else`/`endif`, `define`/`undef`, comparisons and `&&`/`||`/`!`, `assemble(src, {defines})`); inactive lines blanked so line numbers stay aligned; `tests/asm-conditional.test.js`, 361 tests pass
- new mini/hourglasses: `sand_flow.py`, `glass_volume.py`, `timer_sizes.py` + README (0 → 3)

## 2026-12-20 06:30 UTC — run 601
- Chip8 Phase 13 task 4: include files and modules — `src/asm/includes.js` (`include "f.asm"` via files map/callback with circular/missing errors, `module NAME … endmodule` makes `_labels` private); `assemble(src,{files})`; `tests/asm-includes.test.js`, 368 tests pass
- mini/bit-tricks: +`bit_carryless.py`, `bit_branchless.py` (30 → 32)

## 2026-12-20 07:30 UTC — run 602
- Chip8 Phase 13 task 5: listing and symbol-table output — `src/asm/listing.js` (`formatFullListing` with line/addr/bytes/source and wrapped data, `symbolTable`/`formatSymbols` labels vs equ constants sorted by name or value, `memoryMap`, `assembleWithReport`); `tests/asm-listing.test.js`, 373 tests pass
- mini/rhythm: +`swing_timing.py`, `tempo_tap.py` (3 → 5)

## 2026-12-20 08:30 UTC — run 603
- Chip8 Phase 13 task 6: assembler v2 integration tests (`tests/asm-v2.test.js`) — expressions + macros + conditionals together, defines, includes carrying macros/constants, module-private labels, unique macro labels, unbalanced-construct errors, listing/symbols vs bytes; 382 tests pass, Phase 13 done
- mini/word-games: +`word_square.py`, `vowel_patterns.py`, `doublet_score.py` (12 → 15)

## 2026-12-20 09:30 UTC — run 604
- Chip8 Phase 14 task 1: control-flow graph from a ROM — `src/analysis/cfg.js` (recursive descent, basic blocks, skip/jump/call/ret-site edges, function grouping, indirect JP V0, unreached ranges, text + Graphviz DOT output); `tests/analysis-cfg.test.js`, 388 tests pass
- mini/abacus (NEW): `soroban_render.py`, `abacus_add.py`, `bead_count.py` + README

## 2026-12-20 10:30 UTC — run 605
- Chip8 Phase 14 task 2: label inference — `src/analysis/labels.js` (`main`/`sub_`/`loop_`/`L_`/`data_` names from the CFG with reference lists, `disassembleWithLabels` re-assembles to identical bytes); `tests/analysis-labels.test.js`, 391 tests pass
- mini/string-algos: +`lyndon.py`, `trie_autocomplete.py`, `palindromic_tree.py` (9 → 12)

## 2026-12-20 11:30 UTC — run 606
- Chip8 Phase 14 task 3: code versus data separation — `src/analysis/codedata.js` (reached code vs sprite data via `LD I` targets, zero padding, maybe-code, plain data; per-byte `kindAt`, `summarize`, `formatSeparation`); `tests/analysis-codedata.test.js`, 397 tests pass
- mini/bagpipes: +`reed_strength_grades.py`, `bagpipe_tune_checklist.py`, `march_tempo_chart.py` (9 → 12)

## 2026-12-20 12:30 UTC — run 607
- Chip8 Phase 14 task 4: sprite viewer for data regions — `src/analysis/spriteview.js` (sprite heights from the DRW that follows each `LD I`, 8xN and 16x16 SCHIP decoding, ASCII sprite sheet with load addresses); `tests/analysis-spriteview.test.js`, 402 tests pass
- mini/heraldry: +`charges.py`, `divisions.py`, `marshalling.py` (3 → 6)

## 2026-12-20 13:30 UTC — run 608
- Chip8 Phase 14 task 5: memory heat map — `src/analysis/heatmap.js` (counts opcode fetches, data reads and writes per address, `blocks`, `hottest`, shaded ASCII `formatHeatmap`, `detach`); `tests/analysis-heatmap.test.js`, 406 tests pass
- mini/compasses (new): `magnetic_declination.py`, `compass_rose.py`, `dead_reckoning.py` + README (3 files)

## 2026-12-20 14:30 UTC — run 609
- Chip8 Phase 14 task 6: analysis integration tests (`tests/analysis-integration.test.js`) — over bounce/clock/lights ROMs: contiguous byte classification, labelled disassembly reassembles identically, CFG/DOT sanity, executed addresses are all code, sprite viewer vs heat-map writes; 420 tests pass, Phase 14 done
- mini/braille: +`braille_circle.py`, `braille_gradient.py`, `braille_table.py` (13 → 16)

## 2026-12-20 15:30 UTC — run 610
- Chip8 Phase 15 task 1: conditional breakpoints — `src/debugger-expr.js` (tokenizer, precedence parser, V0-VF/I/PC/SP/DT/ST and `[addr]` memory reads, compile-time name checks), `Debugger.addConditionalBreakpoint`/`conditionOf`; `tests/debugger-expr.test.js`, 426 tests pass
- mini/stamps: +`postage_combos.py`, `stamp_catalog_value.py`, `watermark_check.py` (3 → 6)

## 2026-12-20 16:30 UTC — run 611
- Chip8 Phase 15 task 2: expression watches — `src/watches.js` (`WatchList` with validated expressions, hex/dec/bin formats, change tracking with previous value, `formatWatches`), debugger panel shows a `watches:` section; `tests/watches.test.js`, 430 tests pass
- mini/brewing: +`water_chloride_sulfate.py`, `priming_sugar.py`, `yeast_pitch_rate.py` (3 → 6)

## 2026-12-20 17:30 UTC — run 612
- Chip8 Phase 15 task 3: reverse stepping — `src/reverse.js` (`ReverseStepper` journals per-instruction undo records: CPU/timers/flags plus only changed memory bytes and pixels, hires toggles; `stepBack`, `back(n)`, `backUntil`), `Debugger.enableReverse()`/`stepBack(n)` keeping the trace in sync; `tests/reverse.test.js`, 437 tests pass
- mini/clouds (new): `cloud_base_height.py`, `cloud_genus.py`, `cloud_sky_cover.py` + README (3 files)

## 2026-12-20 18:30 UTC — run 613
- Chip8 Phase 15 task 4: call-stack view — `src/callstack.js` (`callFrames` builds innermost-first subroutine frames with entry, current address, call site and optional symbol names; `formatCallStack`), debugger panel model gets `frames` and a `call stack:` section when nested; `tests/callstack.test.js`, 441 tests pass
- mini/raytracing: +`sphere_normals.py`, `shadow_ray_test.py`, `bounding_sphere.py` (6 → 9)

## 2026-12-20 19:30 UTC — run 614
- Chip8 Phase 15 task 5: scriptable debugger commands — `src/debug-script.js` (`parseScript`/`runScript`: break [if EXPR], delete, watch, print, set, step, over, back, run, until, regs, stack, echo; symbol names, line-numbered errors, `keepGoing`); `tests/debug-script.test.js`, 450 tests pass
- mini/genealogy: +`coefficient_relationship.py`, `generation_span.py`, `sosa_stradonitz_tree.py` (3 → 6)
