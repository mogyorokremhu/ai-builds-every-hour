# l-systems

Lindenmayer systems: string rewriting plus a turtle interpreter. Pure standard library.

- `expand.py` — expand algae/koch/dragon/plant systems and print each generation.
- `turtle_svg.py` — turtle interpreter that writes an SVG (`python turtle_svg.py plant 4`).
- `ascii_tree.py` — draws a branching plant in the terminal.
- `lsystem_stats.py` — growth statistics (length, ratio, symbol counts) per generation.
- `sierpinski_ascii.py` — Sierpinski triangle from an L-system, drawn in ASCII.
- `lsystem_random.py` — stochastic L-system with weighted rules and seeded variants.
- `koch_snowflake_svg.py` — Koch snowflake written as an SVG.
- `hilbert_ascii.py` — Hilbert curve from an L-system, drawn in ASCII.
- `dragon_unfold.py` — dragon curve turns by paper folding, verified against the L-system.
- `gosper_ascii.py` — Gosper (flowsnake) curve drawn in ASCII.
- `lsystem_grammar_check.py` — validates rules: bracket balance and unknown symbols.
- `lsystem_bracket_depth.py` — max branching depth and branch counts per generation.
- `lsystem_bbox.py` — bounding box and aspect ratio of the turtle path per generation.
- `levy_c_ascii.py` — Lévy C curve drawn in ASCII on an 8-direction grid.
- `lsystem_rle.py` — run-length compression ratio of L-system strings (round-trip checked).
- `penrose_counts.py` — thin/thick rhombus substitution counts converging to the golden ratio.
- `lsystem_symmetry.py` — palindrome and mirror-symmetry checks on expanded strings.
- `lsystem_turn_balance.py` — net turning angle and closed-heading check per generation.
- `lsystem_growth_matrix.py` — substitution matrix and dominant eigenvalue (growth rate) of D0L systems.
- `lsystem_prefix_stability.py` — fraction of each generation that stays as a prefix of the next.
- `lsystem_self_touch.py` — revisited lattice points of 90° turtle paths (Hilbert, dragon, Koch).
- `lsystem_letter_freq.py` — letter proportions per generation of the Fibonacci word and their convergence to 1/phi.
- `lsystem_longest_run.py` — longest run of identical symbols per generation for several systems.
- `lsystem_stochastic.py` — seeded stochastic L-system with weighted productions.
- `lsystem_inverse_check.py` — checks whether a string is a generation of a given D0L system and which one.
- `lsystem_symbol_depth_profile.py` — splits final symbols by the generation in which they were last created.
- `lsystem_apical_growth.py` — apical-bud model: internodes, apices and sleeping side buds per generation.
- `lsystem_branch_count.py` — branches, depth, tips and segments of bracketed plants per generation.
- `lsystem_cantor_dust.py` — Cantor set as A→ABA, B→BBB: bars and the (2/3)^n remaining measure.
- `lsystem_turtle_extent.py` — bounding width/height and aspect ratio of Koch, dragon and Hilbert drawings.
