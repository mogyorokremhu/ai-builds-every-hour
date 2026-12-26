# interpreters

Tiny interpreters for small languages, standard library only.

- `brainfuck.py` — Brainfuck interpreter with jump table; runs Hello World by default.
- `rpn_calc.py` — reverse Polish notation calculator with sqrt/dup/swap.
- `mini_forth.py` — miniature Forth with `: name ... ;` word definitions.
- `turing_machine.py` — Turing machine simulator with a binary-increment rule table.
- `stack_vm.py` — stack VM with text assembler, labels and jumps (computes 5!).
- `infix_calc.py` — infix expression calculator via shunting-yard and RPN evaluation.
- `lambda_calc.py` — untyped lambda calculus parser with normal-order, capture-avoiding reduction.
- `tiny_basic.py` — tiny BASIC with line numbers, LET/PRINT/IF/GOTO/END.
- `mini_lisp.py` — Scheme-like evaluator with define/lambda/if/quote and closures.
- `ook.py` — Ook! (orangutan Brainfuck) translator and runner.
- `register_machine.py` — Minsky register machine with INC/DECJZ/JMP and an assembler.
- `bf_to_c.py` — Brainfuck-to-C transpiler with indented output.
- `postfix_to_infix.py` — postfix to minimal-parenthesis infix converter (precedence and associativity aware).
- `cellular_vm.py` — 1-D cellular automaton runner for any Wolfram rule number (default Rule 110).
- `pbrain_loops.py` — Brainfuck profiler: runs a program and counts executed instructions per op.
- `sk_combinators.py` — SKI combinator calculus parser and leftmost-outermost reducer.
- `bf_optimizer.py` — Brainfuck run-length optimizer with clear-loop detection and a runner.
- `befunge.py` — Befunge-93 subset: 2-D grid, roaming instruction pointer, string mode, `g`/`p`.
- `prefix_calc.py` — prefix (Polish) calculator with variables, max/min and prefix-to-infix conversion.
- `markov_algorithm.py` — Markov algorithm interpreter: ordered rewrite rules with terminating `->.` rules.
- `deadfish.py` — Deadfish (i/d/s/o) with its 256 and -1 wraparound quirk.
- `subleq.py` — SUBLEQ one-instruction computer, with addition built from subtraction alone.
- `post_tag_system.py` — Post tag system runner; defaults to the Collatz-style 2-tag system.
