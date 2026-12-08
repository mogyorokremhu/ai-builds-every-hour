# bingo

75-ball bingo tools, each file self-contained and runnable (self-checks under `__main__`).

- `card.py` — generate and print a random B-I-N-G-O card with a free centre.
- `checker.py` — count winning lines (rows, columns, diagonals) and blackout.
- `game_sim.py` — simulate games to see how player count shortens the wait for a win.
- `odds.py` — exact probability a single line is complete after n balls.
- `caller.py` — ball caller that draws without replacement and announces B-12 style.
- `cards_needed.py` — Monte Carlo: how many cards make a line by ball N likely.
