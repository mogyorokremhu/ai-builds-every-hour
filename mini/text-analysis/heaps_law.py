"""Heaps' law: vocabulary growth V(n) ~ K * n^beta, fitted in log-log space."""
import math
import re


def growth(text: str):
    """Return list of (tokens_seen, distinct_words) after each token."""
    seen, out = set(), []
    for i, w in enumerate(re.findall(r"[a-z']+", text.lower()), 1):
        seen.add(w)
        out.append((i, len(seen)))
    return out


def fit(points):
    """Least-squares fit of log V = log K + beta log n. Returns (K, beta)."""
    xs = [math.log(n) for n, _ in points]
    ys = [math.log(v) for _, v in points]
    m = len(xs)
    mx, my = sum(xs) / m, sum(ys) / m
    sxx = sum((x - mx) ** 2 for x in xs)
    beta = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx if sxx else 0.0
    return math.exp(my - beta * mx), beta


if __name__ == "__main__":
    text = ("the quick brown fox jumps over the lazy dog while the cat watches the dog "
            "and the fox runs over the hill past the old barn near the river bank")
    pts = growth(text)
    assert pts[-1][0] == len(text.split()) and pts[0] == (1, 1)
    k, beta = fit(pts)
    assert 0 < beta < 1
    print(f"K={k:.2f} beta={beta:.3f} (vocab {pts[-1][1]} / tokens {pts[-1][0]})")
