"""Plan a show's shell mix: split a total shell count across a ramp-up, body and finale."""


def plan(total: int, ramp: float = 0.2, finale: float = 0.25) -> dict:
    """Return shell counts per segment; rounding remainder goes to the body."""
    if total < 3 or ramp + finale >= 1:
        raise ValueError("need total >= 3 and ramp + finale < 1")
    r, f = round(total * ramp), round(total * finale)
    return {"ramp": r, "body": total - r - f, "finale": f}


def shells_per_minute(counts: dict, minutes: float) -> dict:
    return {k: round(v / (minutes * w), 1) for (k, v), w in
            zip(counts.items(), (0.2, 0.55, 0.25))}


if __name__ == "__main__":
    c = plan(120)
    print(c, shells_per_minute(c, 10))
