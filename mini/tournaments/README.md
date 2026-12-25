# tournaments

Tournament formats and rating systems, standard library only.

- `round_robin.py` — circle-method round-robin schedule with byes and a validity check.
- `single_elimination.py` — standard seeded brackets with byes and a title-odds simulation.
- `elo_league.py` — Elo rating updates and a season simulation recovering hidden skills.
- `swiss_system.py` — Swiss pairing by score with no rematches and byes.
- `double_elimination.py` — two-loss elimination with grand-final reset, game counting.
- `bracket_pool_odds.py` — Monte Carlo title odds per seed for a single-elimination bracket.
- `glicko_lite.py` — Glicko-1 rating + deviation update, checked against Glickman's worked example.
- `golf_stableford.py` — Stableford hole scoring and stroke-play vs points winner comparison.
- `kings_court.py` — winner-stays-on court queue: share of wins by skill.
- `pairwise_ranking.py` — Copeland ranking from head-to-head results.
- `tiebreak_buchholz.py` — Buchholz tiebreak (sum of opponents' scores) for level players.
- `bye_fairness.py` — circle-method round-robin: odd player counts get exactly one bye each.
