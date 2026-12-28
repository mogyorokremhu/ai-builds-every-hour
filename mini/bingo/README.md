# bingo

75-ball bingo tools, each file self-contained and runnable (self-checks under `__main__`).

- `card.py` — generate and print a random B-I-N-G-O card with a free centre.
- `checker.py` — count winning lines (rows, columns, diagonals) and blackout.
- `game_sim.py` — simulate games to see how player count shortens the wait for a win.
- `odds.py` — exact probability a single line is complete after n balls.
- `caller.py` — ball caller that draws without replacement and announces B-12 style.
- `cards_needed.py` — Monte Carlo: how many cards make a line by ball N likely.
- `pattern_odds.py` — Monte Carlo median ball for four corners, X and postage stamp.
- `free_space.py` — how much the free centre helps a line.
- `card_uniqueness.py` — how many distinct cards exist and collision odds.
- `ball_streaks.py` — how long a run of same-letter balls a draw usually contains.
- `letter_balance.py` — count balls per letter in a draw and measure how uneven it is.
- `double_bingo.py` — Monte Carlo odds of two or more completed lines by ball N.
