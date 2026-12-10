"""Prefix (Polish notation) calculator: '+ 1 * 2 3' -> 7, with nested expressions and variables."""
import sys

OPS = {
    "+": lambda a, b: a + b, "-": lambda a, b: a - b, "*": lambda a, b: a * b,
    "/": lambda a, b: a / b, "^": lambda a, b: a ** b, "%": lambda a, b: a % b,
    "max": max, "min": min,
}


def evaluate(expr: str, env: dict[str, float] | None = None) -> float:
    """Evaluate a prefix expression by scanning tokens right-to-left with a stack."""
    env = env or {}
    stack: list[float] = []
    for tok in reversed(expr.split()):
        if tok in OPS:
            if len(stack) < 2:
                raise ValueError(f"operator {tok!r} needs two operands")
            a, b = stack.pop(), stack.pop()
            stack.append(OPS[tok](a, b))
        elif tok in env:
            stack.append(env[tok])
        else:
            try:
                stack.append(float(tok))
            except ValueError:
                raise ValueError(f"unknown token {tok!r}") from None
    if len(stack) != 1:
        raise ValueError("malformed expression")
    return stack[0]


def to_infix(expr: str) -> str:
    """Convert prefix to fully parenthesised infix."""
    stack: list[str] = []
    for tok in reversed(expr.split()):
        if tok in OPS:
            a, b = stack.pop(), stack.pop()
            stack.append(f"({a} {tok} {b})" if tok not in ("max", "min") else f"{tok}({a}, {b})")
        else:
            stack.append(tok)
    return stack[0]


if __name__ == "__main__":
    for e in (sys.argv[1:] and [" ".join(sys.argv[1:])]) or ["+ 1 * 2 3", "- ^ 2 10 / 100 4", "max x * 3 y"]:
        print(f"{e}  =>  {to_infix(e)}  =  {evaluate(e, {'x': 5, 'y': 4})}")
