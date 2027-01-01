# automata

Finite and pushdown automata demos, standard library only. Run from this folder.

- `dfa.py` — DFA class plus "divisible by n" and "ends with ab" machines.
- `nfa_to_dfa.py` — subset construction turning an NFA into a DFA.
- `pda.py` — pushdown recognizers for balanced brackets and a^n b^n.
- `turing_machine.py` — Turing machine runner with binary increment and palindrome machines.
- `dfa_minimize.py` — DFA minimisation by partition refinement.
- `regex_to_nfa.py` — Thompson construction from regex to NFA, with simulation.
- `dfa_product.py` — product construction for DFA intersection and union.
- `epsilon_closure.py` — epsilon-NFA closure and simulation for (a|b)*abb.
- `dfa_equivalence.py` — BFS equivalence check of two DFAs with a counterexample word.
- `moore_machine.py` — Moore machine (state outputs) computing a binary number mod 3.
- `mealy_machine.py` — Mealy machine serial binary adder.
- `dfa_complement.py` — DFA complement plus BFS shortest accepted word.
- `dfa_union_words.py` — counts accepted words per length with DP over state distributions.
- `nfa_reverse.py` — NFA reversal (flip edges, swap start/accept) with a check.
- `dfa_dot.py` — exports a DFA as Graphviz DOT text.
- `nfa_union.py` — NFA union with a fresh epsilon-start, cross-checked against both inputs.
- `dfa_reachable.py` — reachable vs dead states of a DFA.
- `pumping_check.py` — brute-force pumping-lemma split search (regular vs a^n b^n).
- `nfa_concat.py` — NFA concatenation with epsilon links and an acceptance check.
- `nfa_star.py` — Kleene star construction, verified on (ab)*.
- `dfa_shortest_word.py` — BFS for the shortest accepted word of a DFA.
- `dfa_to_regex.py` — DFA to regular expression by state elimination, checked with `re`.
- `dfa_counting.py` — count accepted strings per length via DP (Fibonacci demo).
- `hopcroft_partition.py` — partition refinement into equivalent-state classes.
- `dfa_complement_check.py` — exhaustively checks a DFA and its complement never agree.
- `dfa_distinguish.py` — shortest word separating two DFAs via BFS on state pairs.
- `nfa_accepts_trace.py` — prints the live NFA state set after every input symbol.
