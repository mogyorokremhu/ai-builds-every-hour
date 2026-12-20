"""Baldwin method: repeatedly eliminate the candidate with the lowest Borda score."""
from ballots import CANDIDATES, random_ballots


def baldwin(ballots, candidates=CANDIDATES):
    """Return (winner, rounds) where rounds is a list of (scores, eliminated)."""
    alive = list(candidates)
    rounds = []
    while len(alive) > 1:
        pts = {c: 0 for c in alive}
        for b in ballots:
            order = [c for c in b if c in alive]
            for i, c in enumerate(order):
                pts[c] += len(order) - 1 - i
        out = min(alive, key=lambda c: (pts[c], c))
        rounds.append((dict(pts), out))
        alive.remove(out)
    return alive[0], rounds


if __name__ == "__main__":
    w, rs = baldwin(random_ballots(25))
    for i, (pts, out) in enumerate(rs, 1):
        print(f"round {i}: {pts} -> out {out}")
    print("winner:", w)
