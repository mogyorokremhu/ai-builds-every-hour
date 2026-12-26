"""Filter flow check: turnover per hour, and whether it fits a species group."""

TARGET = {"betta": (1, 3), "community": (4, 6), "planted": (3, 5), "reef": (10, 20), "cichlid": (6, 10)}


def turnover(flow_lph: float, volume_l: float, clogging: float = 0.25) -> float:
    """Effective turnovers per hour after derating for a partly clogged media (fraction lost)."""
    return round(flow_lph * (1 - clogging) / volume_l, 2)


def verdict(kind: str, t: float) -> str:
    lo, hi = TARGET[kind]
    return "too weak" if t < lo else "too strong" if t > hi else "good"


if __name__ == "__main__":
    for kind in TARGET:
        t = turnover(600, 100)
        print(f"{kind:9} 600 L/h in 100 L -> {t}x/h: {verdict(kind, t)}")
