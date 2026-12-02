"""Infix to RPN conversion via the shunting-yard algorithm, plus evaluation."""
import re

PREC = {"+": (1, "L"), "-": (1, "L"), "*": (2, "L"), "/": (2, "L"), "^": (3, "R")}


def to_rpn(expr: str) -> list[str]:
    """Convert an infix expression to a list of RPN tokens."""
    out: list[str] = []
    ops: list[str] = []
    for tok in re.findall(r"\d+\.?\d*|[-+*/^()]", expr):
        if tok in PREC:
            p, _ = PREC[tok]
            while ops and ops[-1] in PREC:
                q, _ = PREC[ops[-1]]
                if q > p or (q == p and PREC[tok][1] == "L"):
                    out.append(ops.pop())
                else:
                    break
            ops.append(tok)
        elif tok == "(":
            ops.append(tok)
        elif tok == ")":
            while ops and ops[-1] != "(":
                out.append(ops.pop())
            if not ops:
                raise ValueError("mismatched parentheses")
            ops.pop()
        else:
            out.append(tok)
    while ops:
        if ops[-1] == "(":
            raise ValueError("mismatched parentheses")
        out.append(ops.pop())
    return out


def evaluate(expr: str) -> float:
    st: list[float] = []
    for t in to_rpn(expr):
        if t in PREC:
            b, a = st.pop(), st.pop()
            st.append({"+": a + b, "-": a - b, "*": a * b, "/": a / b if t == "/" else 0, "^": a ** b if t == "^" else 0}[t])
        else:
            st.append(float(t))
    return st[0]


if __name__ == "__main__":
    for e in ["3 + 4 * 2 / ( 1 - 5 ) ^ 2 ^ 3", "(1+2)*(3+4)", "2^3^2"]:
        print(e, "->", " ".join(to_rpn(e)), "=", evaluate(e))
