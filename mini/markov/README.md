# markov

Markov chains, standard library only. Each runs with no args as a demo + self-check.

- `text_chain.py` — word-level Markov text generator (any order, seeded).
- `stationary.py` — stationary distribution of a weather chain by power iteration.
- `random_walk.py` — gambler's ruin: simulation vs exact probability.
- `ngram_entropy.py` — conditional character entropy of a text for Markov orders 0–3.
- `pagerank.py` — PageRank as a random-surfer chain's stationary distribution.
- `absorbing.py` — expected steps to absorption with exact fractions (drunkard's walk).
- `mixing_time.py` — steps for worst-case start to get within TV distance eps of stationarity.
- `hitting_times.py` — exact expected hitting times (random walk on a cycle).
- `chain_classes.py` — communicating classes, recurrent/transient, and period of states.
- `hmm_viterbi.py` — Viterbi decoding of the most likely hidden weather path.
- `forward_algorithm.py` — HMM sequence likelihood via the forward algorithm.
- `metropolis.py` — Metropolis-Hastings sampling of a discrete target distribution.
- `gamblers_ruin.py` — exact vs simulated ruin probability.
- `lumping.py` — strong lumpability check and lumped matrix.
- `reversibility.py` — detailed-balance test for reversible chains.
