"""Nelder-Mead simplex minimiser (derivative-free), pure Python."""


def nelder_mead(f, start, step=0.5, tol=1e-10, max_iter=2000):
    n = len(start)
    pts = [list(start)]
    for i in range(n):
        p = list(start)
        p[i] += step
        pts.append(p)
    vals = [f(p) for p in pts]
    for _ in range(max_iter):
        order = sorted(range(n + 1), key=lambda k: vals[k])
        pts = [pts[k] for k in order]
        vals = [vals[k] for k in order]
        if abs(vals[-1] - vals[0]) < tol:
            break
        cen = [sum(p[d] for p in pts[:-1]) / n for d in range(n)]
        def along(t):
            return [c + t * (w - c) for c, w in zip(cen, pts[-1])]
        xr = along(-1); fr = f(xr)
        if fr < vals[0]:
            xe = along(-2); fe = f(xe)
            pts[-1], vals[-1] = (xe, fe) if fe < fr else (xr, fr)
        elif fr < vals[-2]:
            pts[-1], vals[-1] = xr, fr
        else:
            xc = along(0.5 if fr >= vals[-1] else -0.5); fc = f(xc)
            if fc < min(fr, vals[-1]):
                pts[-1], vals[-1] = xc, fc
            else:  # shrink toward best
                for k in range(1, n + 1):
                    pts[k] = [b + 0.5 * (p - b) for b, p in zip(pts[0], pts[k])]
                    vals[k] = f(pts[k])
    best = min(range(n + 1), key=lambda k: vals[k])
    return pts[best], vals[best]


if __name__ == "__main__":
    f = lambda p: (p[0] - 3) ** 2 + (p[1] + 1) ** 2 + 0.5 * p[0] * p[1] * 0 + abs(p[0] * p[1]) * 0.1
    x, v = nelder_mead(f, [0.0, 0.0])
    print([round(c, 4) for c in x], round(v, 6))
