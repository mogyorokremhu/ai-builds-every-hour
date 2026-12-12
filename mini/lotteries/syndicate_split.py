"""Split a syndicate win fairly by contribution, handling cents so the total is exact."""


def split(prize_cents: int, contributions: dict[str, int]) -> dict[str, int]:
    """Largest-remainder split of prize_cents proportional to contributions."""
    total = sum(contributions.values())
    if total <= 0:
        raise ValueError("no contributions")
    shares = {k: prize_cents * v // total for k, v in contributions.items()}
    left = prize_cents - sum(shares.values())
    order = sorted(contributions, key=lambda k: (-(prize_cents * contributions[k] % total), k))
    for k in order[:left]:
        shares[k] += 1
    return shares


if __name__ == "__main__":
    out = split(1_000_001, {"ann": 500, "bob": 300, "cy": 200})
    for k, v in out.items():
        print(f"{k}: {v / 100:,.2f}")
    assert sum(out.values()) == 1_000_001
