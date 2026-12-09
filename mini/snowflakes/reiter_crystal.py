"""Reiter's cellular snowflake model on a hex grid (axial coordinates), printed as ASCII.

Usage: python reiter_crystal.py [alpha] [beta] [gamma] [steps]
"""
import sys

DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1)]


def grow(alpha: float = 1.0, beta: float = 0.4, gamma: float = 0.001, steps: int = 60, r: int = 20):
    """Return {(q, s): mass}; cells with mass >= 1 are ice."""
    cells = [(q, s) for q in range(-r, r + 1) for s in range(-r, r + 1) if abs(q + s) <= r]
    u = {c: beta for c in cells}
    u[(0, 0)] = 1.0
    for _ in range(steps):
        ice = {c for c, v in u.items() if v >= 1.0}
        recv = set(ice)
        for q, s in ice:
            recv.update((q + dq, s + ds) for dq, ds in DIRS)
        # split into receptive part v (no diffusion, +gamma) and diffusing part w
        v = {c: (u[c] + gamma if c in recv else 0.0) for c in cells}
        w = {c: (0.0 if c in recv else u[c]) for c in cells}
        new = {}
        for c in cells:
            q, s = c
            avg = sum(w.get((q + dq, s + ds), beta if (q + dq, s + ds) not in u else 0.0) for dq, ds in DIRS) / 6
            new[c] = v[c] + w[c] + alpha / 2 * (avg - w[c])
        u = new
    return u


def render(u, r: int = 20) -> str:
    rows = []
    for s in range(-r, r + 1):
        row = ' ' * abs(s)
        for q in range(-r, r + 1):
            if abs(q + s) <= r:
                row += ('#' if u[(q, s)] >= 1.0 else '.') + ' '
        rows.append(row.rstrip())
    return '\n'.join(rows)


if __name__ == '__main__':
    defaults = [1.0, 0.4, 0.001]
    given = [float(x) for x in sys.argv[1:4]]
    alpha, beta, gamma = given + defaults[len(given):]
    n = int(sys.argv[4]) if len(sys.argv) > 4 else 60
    field = grow(alpha, beta, gamma, steps=n)
    print(render(field))
    frozen = sum(1 for x in field.values() if x >= 1.0)
    ring = {field[d] >= 1.0 for d in DIRS}
    assert len(ring) == 1, 'six-fold symmetry broken'
    print('frozen cells:', frozen)
