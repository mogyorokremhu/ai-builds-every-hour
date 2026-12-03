"""Brainfuck run-length optimizer: collapses repeated ops and clear loops.
Usage: python bf_optimizer.py "+++[-]>>>" """
import re
import sys


def optimize(src: str) -> list:
    """Return list of (op, count) tuples; '[-]' becomes ('clear', 1)."""
    code = "".join(c for c in src if c in "><+-.,[]").replace("[-]", "C")
    return [("clear" if m[0] == "C" else m[0], len(m)) for m in re.findall(r"(\++|-+|>+|<+|C|\.|,|\[|\])", code)]


def run(ops, max_steps: int = 1_000_000) -> str:
    jump, stack = {}, []
    for i, (o, _) in enumerate(ops):
        if o == "[":
            stack.append(i)
        elif o == "]":
            j = stack.pop(); jump[i], jump[j] = j, i
    tape, p, pc, out = [0] * 30000, 0, 0, []
    while pc < len(ops) and max_steps:
        max_steps -= 1
        o, n = ops[pc]
        if o == "+": tape[p] = (tape[p] + n) % 256
        elif o == "-": tape[p] = (tape[p] - n) % 256
        elif o == ">": p += n
        elif o == "<": p -= n
        elif o == "clear": tape[p] = 0
        elif o == ".": out.append(chr(tape[p]))
        elif o == "[" and tape[p] == 0: pc = jump[pc]
        elif o == "]" and tape[p] != 0: pc = jump[pc]
        pc += 1
    return "".join(out)


if __name__ == "__main__":
    prog = sys.argv[1] if len(sys.argv) > 1 else "++++++++[>++++++++<-]>+."
    ops = optimize(prog)
    print(len(prog), "->", len(ops), "ops;", "output:", repr(run(ops)))
