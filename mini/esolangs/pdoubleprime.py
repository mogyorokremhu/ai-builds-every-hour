"""P'' (Boehm's language) interpreter: the ancestor of Brainfuck. Usage: python pdoubleprime.py [code].

Commands: R (move right), L (move left), F (flip the current bit), ( ) loop while the current bit is 1.
The tape is a ring of bits, so moving past either end wraps around.
"""
import sys


def run(code: str, size: int = 16, max_steps: int = 100000) -> str:
    """Execute the program and return the final tape as bits."""
    tape = [0] * size
    jump, stack = {}, []
    for i, c in enumerate(code):
        if c == "(":
            stack.append(i)
        elif c == ")":
            j = stack.pop()
            jump[i], jump[j] = j, i
    ptr = pc = steps = 0
    while pc < len(code) and steps < max_steps:
        c = code[pc]
        if c == "R":
            ptr = (ptr + 1) % size
        elif c == "L":
            ptr = (ptr - 1) % size
        elif c == "F":
            tape[ptr] ^= 1
        elif c == "(" and not tape[ptr]:
            pc = jump[pc]
        elif c == ")" and tape[ptr]:
            pc = jump[pc]
        pc += 1
        steps += 1
    return "".join(map(str, tape))


if __name__ == "__main__":
    prog = sys.argv[1] if len(sys.argv) > 1 else "FRFRRF"
    print(run(prog))
