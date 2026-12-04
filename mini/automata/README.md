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
