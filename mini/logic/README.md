# logic

Boolean logic tools, each self-contained with a built-in check.

- `truth_table.py` — truth table / tautology check for an expression (`and or not ^ ->`).
- `dpll_sat.py` — DPLL SAT solver with unit propagation and a pigeonhole test.
- `quine_mccluskey.py` — minimizes minterms to a minimal sum-of-products.
- `gray_code.py` — Gray code conversion and cyclic single-bit-change check.
- `half_full_adder.py` — gate-level half/full adders chained into a ripple-carry adder.
- `boolean_simplify.py` — verifies boolean-law identities by exhaustive evaluation.
- `nand_universal.py` — builds NOT/AND/OR/XOR from NAND alone and verifies them.
- `two_bit_comparator.py` — gate-level 2-bit comparator checked on all 16 inputs.
- `mux_decoder.py` — 4:1 multiplexer built on a 2:4 decoder, exhaustively verified.
- `demorgan.py` — checks De Morgan's laws for 1–8 variables exhaustively.
- `sr_latch.py` — NOR-based SR latch simulated through set/hold/reset/forbidden states.
- `parity_tree.py` — balanced XOR-tree parity generator with single-bit error detection.
- `ripple_subtractor.py` — 4-bit ripple-borrow subtractor from full subtractors, checked on all 256 pairs.
- `priority_encoder.py` — 4-to-2 priority encoder with a valid flag, exhaustively verified.
- `seven_segment.py` — BCD to seven-segment table, segment-a boolean formula and ASCII renderer.
- `carry_lookahead.py` — 4-bit carry-lookahead adder from generate/propagate signals, verified on all 512 inputs.
- `karnaugh_groups.py` — finds prime-implicant groups on a wrap-around 4-variable Karnaugh map.
- `jk_flipflop.py` — JK flip-flop truth table and a 3-bit synchronous counter built from three of them.
