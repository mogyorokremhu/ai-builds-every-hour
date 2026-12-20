# voting

Voting-system demos on random ranked ballots, standard library only. Run from this folder.

- `ballots.py` — shared random ranked-ballot generator (seeded).
- `irv.py` — plurality vs instant-runoff (ranked-choice) with round-by-round tallies.
- `condorcet.py` — pairwise matrix, Condorcet winner, Copeland and Borda scores.
- `plurality.py` — first-past-the-post with majority check and top-two runoff.
- `approval.py` — approval voting where each voter approves their top k.
- `score_voting.py` — range voting with ranks mapped linearly to 0–10 scores.
- `borda.py` — Borda count points vs plurality first places.
- `coombs.py` — Coombs' method (eliminate the most-last-ranked candidate).
- `manipulation.py` — searches for single voters who can profit from lying under plurality.
- `schulze.py` — Schulze strongest-path method (Condorcet-consistent full ranking).
- `kemeny.py` — Kemeny-Young optimal ranking by brute force over permutations.
- `bucklin.py` — Bucklin majority-by-rounds voting.
- `copeland.py` — Copeland pairwise wins-minus-losses ranking.
- `nanson.py` — Nanson method: eliminate below-average Borda scores each round.
- `condorcet_cycle.py` — finds a Condorcet cycle (voting paradox).
- `baldwin.py` — Baldwin method: eliminate the lowest Borda score each round.
- `ranked_pairs.py` — Tideman ranked pairs: lock strongest majorities without cycles.
- `spoiler_effect.py` — measures how often dropping a loser flips the plurality winner.
