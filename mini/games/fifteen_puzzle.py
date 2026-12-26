"""15-puzzle: solve random scrambles with IDA* (Manhattan distance) and report solution lengths."""
import random

N = 4
GOAL = tuple(list(range(1, N * N)) + [0])


def manhattan(state: tuple) -> int:
    """Sum of tile distances from their goal squares."""
    d = 0
    for i, v in enumerate(state):
        if v:
            g = v - 1
            d += abs(i // N - g // N) + abs(i % N - g % N)
    return d


def neighbors(state: tuple):
    """Yield states reachable by sliding one tile into the blank."""
    z = state.index(0)
    r, c = divmod(z, N)
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < N and 0 <= nc < N:
            j = nr * N + nc
            s = list(state)
            s[z], s[j] = s[j], s[z]
            yield tuple(s)


def scramble(moves: int, rng: random.Random) -> tuple:
    """Random walk from the goal, never undoing the previous move."""
    s, prev = GOAL, None
    for _ in range(moves):
        opts = [n for n in neighbors(s) if n != prev]
        prev, s = s, rng.choice(opts)
    return s


def solve(start: tuple) -> int:
    """Return the optimal number of moves using IDA*."""
    bound = manhattan(start)
    path = [start]

    def search(g: int, bound: int) -> int:
        s = path[-1]
        f = g + manhattan(s)
        if f > bound:
            return f
        if s == GOAL:
            return -1
        best = 10 ** 9
        for n in neighbors(s):
            if len(path) > 1 and n == path[-2]:
                continue
            path.append(n)
            t = search(g + 1, bound)
            if t == -1:
                return -1
            best = min(best, t)
            path.pop()
        return best

    while True:
        t = search(0, bound)
        if t == -1:
            return len(path) - 1
        bound = t


def main() -> None:
    rng = random.Random(15)
    for k in (10, 20, 30):
        s = scramble(k, rng)
        print(f"scramble {k:2d} moves -> optimal {solve(s)} moves")


if __name__ == "__main__":
    main()
