# regex

Regular-expression machinery, standard library only. Each runs with no args as a demo + self-check.

- `thompson_nfa.py` — regex → postfix → Thompson NFA, simulated in lockstep (no backtracking).
- `regex_to_dfa.py` — subset construction turning the NFA into a DFA over a given alphabet.
- `glob_match.py` — shell-style glob matcher (`*`, `?`, classes) checked against `fnmatch`.
- `nfa_to_regex.py` — DFA → regex by state elimination, verified against `re`.
- `regex_derivative.py` — Brzozowski-derivative matcher over a tiny regex AST.
- `wildcard_dp.py` — `?`/`*` wildcard matching via DP, cross-checked by brute force.
