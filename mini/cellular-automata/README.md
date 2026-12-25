# Cellular automata

Tiny text-mode automata, each self-contained.

- `life.py` — Conway's Game of Life on a torus, with a glider.
- `elementary.py` — Wolfram 1-D rules (`python elementary.py 30 20`).
- `langton.py` — Langton's ant on a wrapping grid.
- `brians_brain.py` — Brian's Brain (on / dying / off) on a random torus.
- `wireworld.py` — WireWorld electrons travelling along a wire.
- `highlife.py` — HighLife B36/S23 grown from the R-pentomino.
- `day_and_night.py` — Day & Night B3678/S34678 on a random torus.
- `cyclic.py` — cyclic CA: 5 states chasing each other into spirals.
- `sandpile.py` — abelian sandpile toppling from a single pile (`python sandpile.py 200`).
- `seeds.py` — Seeds B2/S: explosive pattern from two adjacent cells.
- `rule110_triangle.py` — Rule 110 grown from a single cell.
- `forest_fire.py` — forest-fire model with growth, lightning and spreading fire.
- `anneal.py` — Anneal B4678/S35678: noisy torus smoothing into blobs.
- `rule_table.py` — draw several Wolfram rules at once (`python rule_table.py 30 90`).
- `ulam_turmite.py` — 3-colour RLL turmite on a wrapping grid.
- `fredkin.py` — Fredkin replicator (B1357/S02468): odd-neighbour rule that copies patterns.
- `rule30_random.py` — Rule 30 centre column as a random bit/byte stream with run statistics.
- `totalistic.py` — 3-colour 1D totalistic automaton (`python totalistic.py 777`).
- `maze_ca.py` — Maze rule (B3/S12345): noise grows into corridors.
- `diamoeba.py` — Diamoeba (B35678/S5678): blobby amoeba growth from a seed patch.
- `rule184_traffic.py` — Rule 184 traffic model with per-step flow stat (`python rule184_traffic.py 0.6`).
- `coral.py` — Coral (B3/S45678): survive-heavy rule where a small seed dies back.
- `rule90_sierpinski.py` — Rule 90 Sierpinski triangle, verified against Pascal mod 2.
- `epidemic.py` — SIR epidemic CA (S/I/R) with per-generation counts.
- `rule150_xor.py` — Rule 150 (XOR) fractal with a linearity/superposition check.
- `gnarl.py` — Gnarl (B1/S1): sparse set-based simulation growing from two cells.
- `vote.py` — Vote (B5678/S45678) majority rule smoothing random noise.
- `replicator.py` — Replicator (B1357/S1357): odd-neighbour rule that copies any pattern.
- `serviettes.py` — Serviettes (B234/S): lace-like growth from a two-cell seed.
- `rule54.py` — Rule 54 space-time diagram with gliders.
- `rule_symmetry_classes.py` — the 256 elementary rules grouped by mirror/complement symmetry into 88 classes.
- `generations_starwars.py` — Generations rule B2/S345/C4 with fading dying states.
- `hpp_gas.py` — HPP lattice gas with particle and momentum conservation checks.
- `lifelike_census.py` — runs six Life-like B/S rules from one soup and compares their densities.
- `rule_entropy.py` — 3-block entropy of elementary rules' space-time diagrams.
- `glider_count.py` — checks a pattern is a Life glider by shifting after 4 generations.
