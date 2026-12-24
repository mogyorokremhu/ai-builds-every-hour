# regex

Regular-expression machinery, standard library only. Each runs with no args as a demo + self-check.

- `thompson_nfa.py` — regex → postfix → Thompson NFA, simulated in lockstep (no backtracking).
- `regex_to_dfa.py` — subset construction turning the NFA into a DFA over a given alphabet.
- `glob_match.py` — shell-style glob matcher (`*`, `?`, classes) checked against `fnmatch`.
- `nfa_to_regex.py` — DFA → regex by state elimination, verified against `re`.
- `regex_derivative.py` — Brzozowski-derivative matcher over a tiny regex AST.
- `wildcard_dp.py` — `?`/`*` wildcard matching via DP, cross-checked by brute force.
- `nfa_epsilon_closure.py` — epsilon-closure/move on a hand-built NFA with a state trace, checked against `re`.
- `literal_prefix.py` — extracts a regex's required literal prefix to prefilter lines before matching.
- `regex_fuzzer.py` — random regex/string fuzzer comparing a tiny backtracking matcher with `re`.
- `nullable.py` — structural "matches the empty string?" test on a regex AST, fuzzed against `re`.
- `char_class_ranges.py` — merges characters into minimal ranges and renders a `[...]` class, verified vs `re`.
- `count_matches.py` — counts length-n strings accepted by a DFA via DP (Fibonacci), checked by brute force.
