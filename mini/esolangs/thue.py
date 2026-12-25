"""Thue: a string-rewriting esolang with nondeterministic rule choice (deterministic here: first match).

Program lines are `lhs::=rhs`; a line `::=` ends the rules and the rest is the initial state.
A right-hand side of `:::` reads a line from input, `~` prints nothing, and `~text` prints text.
Usage: python thue.py [file]   (runs a built-in hello demo when no file is given)
"""
from __future__ import annotations

import sys

DEMO = "a::=~Hello, Thue!\n::=\naaa\n"


def parse(src: str) -> tuple[list[tuple[str, str]], str]:
    """Split a program into (rules, initial state)."""
    rules, lines = [], src.split("\n")
    for i, line in enumerate(lines):
        if line == "::=":
            return rules, "".join(lines[i + 1:])
        lhs, sep, rhs = line.partition("::=")
        if not sep:
            raise ValueError(f"bad rule: {line!r}")
        rules.append((lhs, rhs))
    raise ValueError("missing '::=' terminator line")


def run(src: str, max_steps: int = 1000, stdin=None) -> str:
    """Execute a Thue program and return everything it printed."""
    rules, state = parse(src)
    out: list[str] = []
    for _ in range(max_steps):
        for lhs, rhs in rules:
            idx = state.find(lhs)
            if idx < 0:
                continue
            if rhs.startswith("~"):
                out.append(rhs[1:])
                rhs = ""
            elif rhs == ":::":
                rhs = (stdin or sys.stdin).readline().rstrip("\n")
            state = state[:idx] + rhs + state[idx + len(lhs):]
            break
        else:
            break
    return "".join(out)


if __name__ == "__main__":
    print(run(open(sys.argv[1]).read() if len(sys.argv) > 1 else DEMO))
