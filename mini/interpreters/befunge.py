"""Befunge-93 subset interpreter: a 2-D grid program with a roaming instruction pointer."""
import random
import sys

HELLO = '"!dlroW ,olleH">:#,_@'


def run(src: str, max_steps: int = 100_000, seed: int = 0) -> str:
    """Run Befunge source and return everything printed."""
    rows = src.split("\n")
    w = max(len(r) for r in rows)
    grid = [list(r.ljust(w)) for r in rows]
    h = len(grid)
    x = y = 0
    dx, dy = 1, 0
    stack: list[int] = []
    out: list[str] = []
    rng = random.Random(seed)
    string_mode = False
    pop = lambda: stack.pop() if stack else 0
    for _ in range(max_steps):
        c = grid[y][x]
        if string_mode:
            if c == '"':
                string_mode = False
            else:
                stack.append(ord(c))
        elif c.isdigit():
            stack.append(int(c))
        elif c == '"':
            string_mode = True
        elif c in "+-*/%`":
            b, a = pop(), pop()
            if c == "+": stack.append(a + b)
            elif c == "-": stack.append(a - b)
            elif c == "*": stack.append(a * b)
            elif c == "/": stack.append(a // b if b else 0)
            elif c == "%": stack.append(a % b if b else 0)
            else: stack.append(int(a > b))
        elif c == "!":
            stack.append(int(pop() == 0))
        elif c in "><^v":
            dx, dy = {">": (1, 0), "<": (-1, 0), "^": (0, -1), "v": (0, 1)}[c]
        elif c == "?":
            dx, dy = rng.choice([(1, 0), (-1, 0), (0, -1), (0, 1)])
        elif c == "_":
            dx, dy = (1, 0) if pop() == 0 else (-1, 0)
        elif c == "|":
            dx, dy = (0, 1) if pop() == 0 else (0, -1)
        elif c == ":":
            v = pop(); stack += [v, v]
        elif c == "\\":
            b, a = pop(), pop(); stack += [b, a]
        elif c == "$":
            pop()
        elif c == ".":
            out.append(f"{pop()} ")
        elif c == ",":
            out.append(chr(pop() % 0x110000))
        elif c == "#":
            x, y = (x + dx) % w, (y + dy) % h
        elif c == "g":
            gy, gx = pop(), pop()
            stack.append(ord(grid[gy][gx]) if 0 <= gy < h and 0 <= gx < w else 0)
        elif c == "p":
            py, px, v = pop(), pop(), pop()
            if 0 <= py < h and 0 <= px < w:
                grid[py][px] = chr(v)
        elif c == "@":
            break
        x, y = (x + dx) % w, (y + dy) % h
    return "".join(out)


if __name__ == "__main__":
    print(run(sys.stdin.read() if not sys.stdin.isatty() and len(sys.argv) > 1 else HELLO))
    # countdown 9..1
    print(run("9>:.1-:#v_@\n ^      <"))
