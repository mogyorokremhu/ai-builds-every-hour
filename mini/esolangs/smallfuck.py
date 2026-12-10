"""Smallfuck interpreter: Brainfuck on a bit tape (no I/O). Usage: python smallfuck.py [code] [tape]."""
import sys


def run(code: str, tape: str, max_steps: int = 100000) -> str:
    """Run smallfuck `code` on a bit string; `*` flips, `<`/`>` move (halt when leaving the tape)."""
    cells = [int(c) for c in tape]
    jump, stack = {}, []
    for i, c in enumerate(code):
        if c == "[":
            stack.append(i)
        elif c == "]":
            j = stack.pop()
            jump[i], jump[j] = j, i
    ptr = pc = steps = 0
    while pc < len(code) and 0 <= ptr < len(cells) and steps < max_steps:
        c = code[pc]
        if c == ">":
            ptr += 1
        elif c == "<":
            ptr -= 1
        elif c == "*":
            cells[ptr] ^= 1
        elif c == "[" and cells[ptr] == 0:
            pc = jump[pc]
        elif c == "]" and cells[ptr] == 1:
            pc = jump[pc]
        pc += 1
        steps += 1
    return "".join(map(str, cells))


if __name__ == "__main__":
    code, tape = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("*>*>*>*", "00000000")
    print(run(code, tape))
    print(run("[>*]", "1000000"))  # fills to the right: 1111111
