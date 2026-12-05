"""Titration curve for a strong/weak acid titrated with a strong base (NaOH).

    python titration.py            # 25 mL 0.10 M acetic acid (Ka=1.8e-5) vs 0.10 M NaOH
"""
import math

KW = 1e-14


def ph_at(volume_ml: float, ca: float = 0.1, va_ml: float = 25.0, cb: float = 0.1,
          ka: float | None = None) -> float:
    """pH after adding volume_ml of base. ka=None means a strong acid."""
    total_l = (va_ml + volume_ml) / 1000
    n_a = ca * va_ml / 1000
    n_b = cb * volume_ml / 1000
    if ka is None:
        net = (n_a - n_b) / total_l
        if abs(net) < 1e-12 and n_a == n_b:
            return 7.0
        if net > 0:
            return -math.log10(net)
        return 14 + math.log10(-net)
    if n_b == 0:  # weak acid alone: solve x^2 + Ka x - Ka C = 0
        c = n_a / total_l
        h = (-ka + math.sqrt(ka * ka + 4 * ka * c)) / 2
        return -math.log10(h)
    if n_b < n_a:  # buffer region
        return -math.log10(ka) + math.log10(n_b / (n_a - n_b))
    if math.isclose(n_a, n_b):  # equivalence: hydrolysis of A-
        kb = KW / ka
        c = n_a / total_l
        oh = (-kb + math.sqrt(kb * kb + 4 * kb * c)) / 2
        return 14 + math.log10(oh)
    excess = (n_b - n_a) / total_l
    return 14 + math.log10(excess)


def curve(step: float = 2.5, end: float = 50.0, **kw) -> list[tuple[float, float]]:
    out, v = [], 0.0
    while v <= end + 1e-9:
        out.append((v, ph_at(v, **kw)))
        v += step
    return out


if __name__ == "__main__":
    for v, p in curve(ka=1.8e-5):
        print(f"{v:5.1f} mL  pH {p:6.2f}  " + "#" * int(p * 3))
