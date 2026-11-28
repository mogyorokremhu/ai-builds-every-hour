"""A tiny Turing machine simulator with binary increment and palindrome checker."""
from __future__ import annotations


def run_tm(rules: dict, tape: str, state: str = "start", blank: str = "_", max_steps: int = 10_000):
    """Run a TM. rules[(state, symbol)] = (new_state, write, move) with move in 'L','R'.

    Halts in state 'halt' (accept) or 'reject'. Returns (final_state, tape_string)."""
    cells = dict(enumerate(tape))
    pos = 0
    for _ in range(max_steps):
        if state in ("halt", "reject"):
            break
        sym = cells.get(pos, blank)
        if (state, sym) not in rules:
            state = "reject"
            break
        state, write, move = rules[(state, sym)]
        cells[pos] = write
        pos += 1 if move == "R" else -1
    lo, hi = min(cells), max(cells)
    return state, "".join(cells.get(i, blank) for i in range(lo, hi + 1)).strip(blank)


INCREMENT = {
    ("start", "0"): ("start", "0", "R"),
    ("start", "1"): ("start", "1", "R"),
    ("start", "_"): ("carry", "_", "L"),
    ("carry", "1"): ("carry", "0", "L"),
    ("carry", "0"): ("halt", "1", "R"),
    ("carry", "_"): ("halt", "1", "R"),
}

# Palindromes over {a,b}: erase an end symbol, match it at the other end.
PALINDROME = {
    ("start", "_"): ("halt", "_", "R"),
    ("start", "a"): ("seek_a", "_", "R"),
    ("start", "b"): ("seek_b", "_", "R"),
    ("seek_a", "a"): ("seek_a", "a", "R"), ("seek_a", "b"): ("seek_a", "b", "R"),
    ("seek_a", "_"): ("check_a", "_", "L"),
    ("seek_b", "a"): ("seek_b", "a", "R"), ("seek_b", "b"): ("seek_b", "b", "R"),
    ("seek_b", "_"): ("check_b", "_", "L"),
    ("check_a", "a"): ("back", "_", "L"), ("check_a", "_"): ("halt", "_", "R"),
    ("check_b", "b"): ("back", "_", "L"), ("check_b", "_"): ("halt", "_", "R"),
    ("back", "a"): ("back", "a", "L"), ("back", "b"): ("back", "b", "L"),
    ("back", "_"): ("start", "_", "R"),
}

if __name__ == "__main__":
    for t in ("0", "1011", "111"):
        print("inc", t, "->", run_tm(INCREMENT, t)[1])
    for t in ("abba", "aba", "ab", ""):
        print("palindrome?", repr(t), run_tm(PALINDROME, t)[0] == "halt")
