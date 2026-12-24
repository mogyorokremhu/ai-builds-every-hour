# chess

Small chess-board experiments.

- `fen_viewer.py` — render a FEN string as an ASCII board.
- `knights_tour.py` — knight's tour via Warnsdorff's heuristic.
- `queens_count.py` — N-queens solution counts, total and distinct under symmetry.
- `material_count.py` — material balance from a FEN string.
- `pawn_structure.py` — doubled and isolated pawns per side from a FEN.
- `attack_map.py` — per-square attack counts for each side from a FEN.
- `fen_validate.py` — check a FEN string for structural problems.
- `square_tools.py` — algebraic/index conversion, square colour, king and knight distance.
- `open_files.py` — open and half-open files from pawn placement in a FEN.
- `knight_moves.py` — knight move counts per square on an empty board, or targets from one square.
- `fen_flip.py` — mirror a FEN left-right or flip colours (swap sides).
- `pgn_stats.py` — count plies, captures, checks, castles and promotions in PGN movetext.
- `bishop_pair.py` — bishop positions per side and whether each holds the bishop pair.
- `passed_pawns.py` — passed pawns for each side from a FEN.
- `fen_to_unicode.py` — render a FEN as a Unicode board with labels.
- `castling_rights.py` — describe the castling field of a FEN and flag rights that contradict the board.
- `square_colors_count.py` — pieces on light vs dark squares for each side from a FEN.
- `fen_move_number.py` — ply count from a FEN's counters plus a rough game-phase guess.
