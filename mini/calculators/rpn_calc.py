"""Reverse Polish notation calculator with a stack trace option."""
import math
import sys

BIN = {"+": lambda a, b: a + b, "-": lambda a, b: a - b, "*": lambda a, b: a * b,
       "/": lambda a, b: a / b, "^": lambda a, b: a ** b, "%": lambda a, b: a % b}
UN = {"sqrt": math.sqrt, "neg": lambda a: -a, "abs": abs, "sin": math.sin, "cos": math.cos, "ln": math.log}


def rpn(expr: str, trace: bool = False) -> float:
    """Evaluate a space separated RPN expression."""
    st: list[float] = []
    for tok in expr.split():
        if tok in BIN:
            if len(st) < 2:
                raise ValueError(f"'{tok}' needs two operands")
            b, a = st.pop(), st.pop()
            st.append(BIN[tok](a, b))
        elif tok in UN:
            if not st:
                raise ValueError(f"'{tok}' needs an operand")
            st.append(UN[tok](st.pop()))
        elif tok == "pi":
            st.append(math.pi)
        else:
            st.append(float(tok))
        if trace:
            print(f"{tok:>5} -> {st}")
    if len(st) != 1:
        raise ValueError(f"leftover stack: {st}")
    return st[0]


if __name__ == "__main__":
    e = " ".join(sys.argv[1:]) or "3 4 + 2 * 5 ^ sqrt"
    print(e, "=", rpn(e, trace=True))
