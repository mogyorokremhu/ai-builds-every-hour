"""Generate a Brainfuck program that prints a given string (delta-coded, with loops for big jumps).
Usage: python bf_gen.py [text]"""
import sys


def gen(text: str) -> str:
    """Return BF that prints text, using a multiplier loop on cell 1 to move cell 0."""
    out, cur = [], 0
    for ch in text:
        d = ord(ch) - cur
        if abs(d) > 9:
            a = int(abs(d) ** 0.5)
            b, r = divmod(abs(d), a)
            s = "+" if d > 0 else "-"
            out.append(">" + "+" * a + "[<" + s * b + ">-]<" + s * r)
        else:
            out.append(("+" if d > 0 else "-") * abs(d))
        out.append(".")
        cur = ord(ch)
    return "".join(out)


def run(code: str) -> str:
    """Tiny BF interpreter (no input) to verify output."""
    jump, st = {}, []
    for i, c in enumerate(code):
        if c == "[":
            st.append(i)
        elif c == "]":
            j = st.pop()
            jump[i], jump[j] = j, i
    tape, p, pc, res = [0] * 30000, 0, 0, []
    while pc < len(code):
        c = code[pc]
        if c == "+": tape[p] = (tape[p] + 1) % 256
        elif c == "-": tape[p] = (tape[p] - 1) % 256
        elif c == ">": p += 1
        elif c == "<": p -= 1
        elif c == ".": res.append(chr(tape[p]))
        elif c == "[" and tape[p] == 0: pc = jump[pc]
        elif c == "]" and tape[p] != 0: pc = jump[pc]
        pc += 1
    return "".join(res)


if __name__ == "__main__":
    t = " ".join(sys.argv[1:]) or "Hello, World!"
    code = gen(t)
    print(code)
    assert run(code) == t
    print(f"({len(code)} chars, verified)")
