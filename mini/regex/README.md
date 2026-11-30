# regex

Regular-expression machinery, standard library only. Each runs with no args as a demo + self-check.

- `thompson_nfa.py` — regex → postfix → Thompson NFA, simulated in lockstep (no backtracking).
- `regex_to_dfa.py` — subset construction turning the NFA into a DFA over a given alphabet.
- `glob_match.py` — shell-style glob matcher (`*`, `?`, classes) checked against `fnmatch`.
