"""SUBLEQ one-instruction computer: `a b c` means mem[b] -= mem[a]; jump to c if the result <= 0.

A negative jump target halts. `add(x, y)` shows addition built from subtraction alone.
"""


def run(mem: list[int], max_steps: int = 10_000) -> list[int]:
    pc = steps = 0
    while 0 <= pc and pc + 2 < len(mem) and steps < max_steps:
        a, b, c = mem[pc:pc + 3]
        mem[b] -= mem[a]
        pc = c if mem[b] <= 0 else pc + 3
        steps += 1
    return mem


def add(x: int, y: int) -> int:
    """x + y using only SUBLEQ: Z -= X; Z -= Y; T -= Z; then Z -= Z to halt."""
    # cells 0..11 code; 12 = X, 13 = Y, 14 = Z (scratch), 15 = T (result)
    mem = [12, 14, 3,  13, 14, 6,  14, 15, 9,  14, 14, -1, x, y, 0, 0]
    return run(mem)[15]


if __name__ == "__main__":
    print("3 + 4 =", add(3, 4))
    print("10 + 0 =", add(10, 0))
