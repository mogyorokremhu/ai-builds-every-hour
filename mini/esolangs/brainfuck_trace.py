"""Step-by-step Brainfuck tracer: prints pointer, cell values and output after each step."""
import sys


def trace(src: str, inp: str = "", limit: int = 200):
    code = [c for c in src if c in "+-<>[].,"]
    jump, st = {}, []
    for i, c in enumerate(code):
        if c == "[":
            st.append(i)
        elif c == "]":
            j = st.pop()
            jump[i], jump[j] = j, i
    tape, p, pc, ip, out, steps = [0] * 16, 0, 0, 0, [], 0
    while pc < len(code) and steps < limit:
        c = code[pc]
        if c == "+": tape[p] = (tape[p] + 1) % 256
        elif c == "-": tape[p] = (tape[p] - 1) % 256
        elif c == ">": p = (p + 1) % len(tape)
        elif c == "<": p = (p - 1) % len(tape)
        elif c == ".": out.append(chr(tape[p]))
        elif c == ",":
            tape[p] = ord(inp[ip]) if ip < len(inp) else 0
            ip += 1
        elif c == "[" and tape[p] == 0: pc = jump[pc]
        elif c == "]" and tape[p] != 0: pc = jump[pc]
        pc += 1
        steps += 1
        yield steps, c, p, tape[:8], "".join(out)


if __name__ == "__main__":
    prog = sys.argv[1] if len(sys.argv) > 1 else "++>+++[<+>-]<."
    for s, c, p, t, o in trace(prog):
        print(f"{s:3d} {c} ptr={p} {t} out={o!r}")
