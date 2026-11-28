"""Stackish: a tiny stack esolang. Tokens: integers push; + - * / dup swap drop over print;
`[ ... ]n` is not supported — use `times` : `3 [ dup * ] times` (quote then count).
Usage: python stackish.py [file]; runs a demo without args."""
import sys


def run(src: str) -> list[int]:
    """Execute a Stackish program and return the final stack."""
    toks = src.replace("[", " [ ").replace("]", " ] ").split()

    def parse(i: int):
        block = []
        while i < len(toks):
            t = toks[i]
            if t == "[":
                sub, i = parse(i + 1)
                block.append(sub)
            elif t == "]":
                return block, i
            else:
                block.append(t)
            i += 1
        return block, i

    prog, _ = parse(0)
    st: list = []

    def ex(block):
        for t in block:
            if isinstance(t, list):
                st.append(t)
            elif t.lstrip("-").isdigit():
                st.append(int(t))
            elif t in "+-*/":
                b, a = st.pop(), st.pop()
                st.append({"+": a + b, "-": a - b, "*": a * b, "/": a // b}[t])
            elif t == "dup": st.append(st[-1])
            elif t == "swap": st[-1], st[-2] = st[-2], st[-1]
            elif t == "drop": st.pop()
            elif t == "over": st.append(st[-2])
            elif t == "print": print(st[-1])
            elif t == "times":
                n, q = st.pop(), st.pop()
                for _ in range(n):
                    ex(q)
            else:
                raise ValueError(f"unknown token {t!r}")

    ex(prog)
    return st


if __name__ == "__main__":
    code = open(sys.argv[1]).read() if len(sys.argv) > 1 else "2 [ dup * ] 3 times print"
    print(run(code))
