# tarot

Tarot toys, standard library only.

- `deck.py` — the full 78-card deck and seeded draws with reversals (`python deck.py seed 3`).
- `spreads.py` — named spreads (three, celtic, choice, single) with position meanings (`python spreads.py celtic seed`).
- `odds.py` — Monte Carlo odds of major arcana in a hand, checked against the exact value.
- `daily.py` — card of the day / week: same date (and name) always gives the same card.
- `numerology.py` — folds a birth date into personality and soul Major Arcana cards.
- `balance.py` — counts suits and majors in a hand and describes the dominant energy.
- `reversals.py` — draws distinct majors, each upright or reversed.
- `card_pairs.py` — counts all card pairs and lists those whose numbers sum to 21.
- `spread_shuffle.py` — riffle-shuffles the 22 majors and measures how far cards move.
- `major_streaks.py` — histogram of the longest run of consecutive majors in a shuffled deck.
- `suit_cycle.py` — deals the minor arcana cycling through the four suits.
- `court_odds.py` — exact odds of at least one court card in hands of 1–N cards.
