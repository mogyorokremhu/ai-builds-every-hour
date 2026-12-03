"""Pythagorean expectation: estimate win% from points scored/allowed."""


def expectation(scored: float, allowed: float, exp: float = 2.0) -> float:
    """Expected win fraction = S^e / (S^e + A^e)."""
    return scored ** exp / (scored ** exp + allowed ** exp)


def main() -> None:
    teams = {"Hawks": (780, 640), "Otters": (700, 700), "Moles": (590, 730)}
    for name, (s, a) in teams.items():
        w = expectation(s, a, 1.83)
        print(f"{name:<8} S={s} A={a}  exp win% {w:.3f}  ~{round(w * 162)} wins/162")
    assert abs(expectation(5, 5) - 0.5) < 1e-12


if __name__ == "__main__":
    main()
