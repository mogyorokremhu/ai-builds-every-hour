"""Kite line safety: does a line's breaking strength cover the expected peak pull?"""


def safety_factor(break_n: float, peak_pull_n: float) -> float:
    """Ratio of breaking strength to peak pull."""
    return break_n / peak_pull_n


def verdict(factor: float) -> str:
    return "unsafe" if factor < 2 else "marginal" if factor < 4 else "ok"


if __name__ == "__main__":
    for name, brk in (("cotton 20lb", 89), ("dacron 50lb", 222), ("dyneema 100lb", 445)):
        f = safety_factor(brk, 60)
        print(f"{name:14s} factor {f:4.1f} -> {verdict(f)}")
