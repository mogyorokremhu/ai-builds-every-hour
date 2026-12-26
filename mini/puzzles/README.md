# 🧩 Puzzles

Self-contained Python puzzle solvers and toys. Each runs with `python <file>.py`
(no dependencies) and most accept optional command-line arguments.

| File | What it does |
|---|---|
| `sudoku_solver.py` | Solves any sudoku with constraint propagation + MRV backtracking |
| `n_queens.py` | Counts all N-Queens solutions with bitmasks and draws one |
| `fifteen_puzzle.py` | Shuffles a 15-puzzle and solves it optimally with IDA* + linear conflict |
| `knights_tour.py` | Knight's tour via Warnsdorff's rule with tie-break lookahead |
| `hanoi.py` | Animated Towers of Hanoi in the terminal |
| `nonogram.py` | Picross solver: line arrangements + propagation + backtracking |
| `lights_out.py` | Lights Out solver: Gaussian elimination over GF(2), fewest presses |
| `mastermind.py` | Knuth's minimax codebreaker (≤ 5 guesses), or `--play` to guess yourself |
| `peg_solitaire.py` | Solves English peg solitaire (33 holes) with symmetry-pruned DFS, replays 31 jumps |
| `cryptarithm.py` | SEND + MORE = MONEY style solver with weighted sums and bound pruning |
| `magic_square.py` | Magic squares of any order: Siamese, doubly-even and Strachey constructions |
| `water_jugs.py` | Shortest pour sequence for jug puzzles via BFS (any number of jugs) |
| `klotski.py` | Klotski sliding blocks: BFS over shape-canonical states, optimal 116-slide solution |
| `skyscrapers.py` | Skyscrapers (visibility clues) via row permutations + column prefix pruning; `--random N` |
| `futoshiki.py` | Futoshiki inequality grids: candidate propagation, hidden singles, MRV backtracking |
| `kakuro.py` | Kakuro cross sums with precomputed digit combos per run; `--random` fills a pattern and solves it back |
| `sokoban.py` | Sokoban: fewest-push A* with dead-square pruning, replay as key strokes, or `--play` |
| `nim.py` | Nim: XOR best move, play vs perfect opponent, Sprague-Grundy values for subtraction games |
| `domino_tiling.py` | Counts domino tilings of an m×n board (broken-profile DP, 8×8 = 12,988,816) and draws a random one |
| `hitori.py` | Hitori solver: backtracking shading with no-touch, duplicate and connectivity checks |
| `minesweeper.py` | Minesweeper + logical auto-solver (subset rule, exact frontier probabilities); `--games N` win rate |
| `bulls_cows.py` | Bulls and Cows solver: filters the candidate pool by feedback; `--solve`, `--stats N` |
| `rush_hour_lite.py` | Rush Hour on a 6x6 board: BFS for the fewest car moves |
| `kenken_check.py` | 4x4 KenKen solver: row permutations checked against cage arithmetic |
| `latin_square.py` | Latin squares: random generation, completing partial squares (MRV backtracking), counting reduced squares |
| `josephus.py` | Josephus problem: O(n) survivor recurrence plus full elimination order |
| `collatz_search.py` | Longest Collatz chain below a limit using a memo table; `--path N` |
| `pascal_mod.py` | Pascal's triangle mod m as ASCII (Sierpinski triangle for m=2) |
| `gray_code.py` | Gray code conversion both ways and the Chinese-rings toggle order |
| `monty_hall.py` | Monty Hall simulation with any number of doors: stay vs switch |
| `fibonacci_word.py` | Fibonacci word substitution and Zeckendorf representations |
| `permutation_rank.py` | Lexicographic rank/unrank of permutations (factorial number system) |
| `sum_of_squares.py` | Sums of two (Fermat) and four (Lagrange) squares |
| `look_and_say.py` | Look-and-say sequence with Conway's constant estimate |
| `happy_numbers.py` | Happy numbers and their digit-square chains |
| `bridge_torch.py` | Bridge-and-torch puzzle: optimal crossing time for any group |
| `catalan.py` | Catalan numbers and balanced-parentheses enumeration |
| `two_sum_pairs.py` | Count pairs with a given sum via hash map, verified by brute force |
| `spiral_matrix.py` | Build an n x n spiral and read a matrix in spiral order |
| `zebra_puzzle.py` | Einstein's zebra puzzle via permutation search with early pruning |
| `pancake_sort.py` | Pancake sorting: greedy flips, BFS-optimal flip count, pancake numbers |
| `kaprekar.py` | Kaprekar's routine: chains to 6174 and the 7-step worst case |
| `collatz_records.py` | Collatz chains with memoisation; record-holding starts below 100000 |
| `nim_game.py` | Nim: nim-sum winning move checked against brute-force minimax |
| `josephus_closed_form.py` | Josephus problem: simulation, recurrence and k=2 closed form agree |
| `subset_sum.py` | Subset sum: DP with back-pointers to find a subset, plus counting all subsets |
| `coin_change.py` | Coin change: fewest coins and number of ways (works for non-canonical coin systems) |
| `lis.py` | Longest increasing subsequence in O(n log n) via patience sorting |
| `stable_marriage.py` | Gale-Shapley stable matching with a blocking-pair verifier |
| `egg_drop.py` | Egg drop puzzle: fewest worst-case drops, checked against a DP |
| `inversions.py` | Inversion counting via merge sort, verified by brute force |
| `ugly_numbers.py` | Ugly numbers via three merge pointers, verified by brute force |
| `staircase_ways.py` | Staircase climbing with 1..k steps: DP count vs enumeration |
| `max_subarray.py` | Kadane's maximum subarray with indices, checked against brute force |
| `rod_cutting.py` | Rod cutting for maximum revenue: DP with piece list, checked against brute force |
| `partition_equal.py` | Split numbers into two equal-sum groups via subset-sum DP |
| `edit_distance.py` | Levenshtein distance with a readable edit script |
| `gcd_water.py` | Two-jug measuring: gcd rule checked against BFS |
| `chicken_nuggets.py` | Largest amount not buildable from pack sizes (Frobenius), DP and closed form |
| `bulb_switches.py` | Toggling bulbs puzzle: only perfect squares stay on |
| `happy_prime.py` | Primes that are also happy numbers |
| `sieve_gaps.py` | Record prime gaps found with a sieve |
| `russian_peasant.py` | Halve/double multiplication with a trace |
| `narcissistic_numbers.py` | Armstrong numbers: digit powers summing to the number |
| `egyptian_fractions.py` | Greedy decomposition into distinct unit fractions |
| `digital_root.py` | Digital root, additive persistence and the mod-9 shortcut |
| `wolf_goat_cabbage.py` | River-crossing classic solved by BFS, printing the 7 crossings |
| `missionaries_cannibals.py` | Missionaries and cannibals for any party size and boat capacity |
| `twelve_coins.py` | Find the odd coin among 12 in 3 weighings; verified on all 24 cases |
| `bulgarian_solitaire.py` | Bulgarian solitaire: iterate pile-splitting until the cycle shows |
| `perfect_shuffle.py` | Faro in/out shuffle orders for decks of any even size |
| `ducci_sequence.py` | Ducci difference sequences and their loops |
