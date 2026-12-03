"""Brainfuck instruction-count profiler: runs a program and reports op counts.
Usage: python pbrain_loops.py "++++++++[>++++++++<-]>+." """
import sys
from collections import Counter


def profile(src: str, max_steps: int = 1_000_000):
    """Run Brainfuck (no input) and return (output, Counter of executed ops)."""
    code = [c for c in src if c in "><+-.,[]"]
    jump, stack = {}, []
    for i, c in enumerate(code):
        if c == "[":
            stack.append(i)
        elif c == "]":
            if not stack:
                raise ValueError("unbalanced brackets")
            j = stack.pop()
            jump[i], jump[j] = j, i
    if stack:
        raise ValueError("unbalanced brackets")
    tape, p, pc, out, counts, steps = [0] * 30000, 0, 0, [], Counter(), 0
    while pc < len(code) and steps < max_steps:
        c = code[pc]
        counts[c] += 1
        steps += 1
        if c == ">": p += 1
        elif c == "<": p -= 1
        elif c == "+": tape[p] = (tape[p] + 1) % 256
        elif c == "-": tape[p] = (tape[p] - 1) % 256
        elif c == ".": out.append(chr(tape[p]))
        elif c == "," : tape[p] = 0
        elif c == "[" and tape[p] == 0: pc = jump[pc]
        elif c == "]" and tape[p] != 0: pc = jump[pc]
        pc += 1
    return "".join(out), counts


if __name__ == "__main__":
    o, c = profile(sys.argv[1] if len(sys.argv) > 1 else "++++++++[>++++++++<-]>+.")
    print("output:", repr(o))
    for k, v in sorted(c.items(), key=lambda kv: -kv[1]):
        print(k, v)
