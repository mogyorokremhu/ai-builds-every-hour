"""Stride scheduling: deterministic proportional share. Pass advances by BIG/tickets; lowest pass runs.

Run: python stride.py
"""
BIG = 10000


def simulate(tickets: dict[str, int], quanta: int) -> list[str]:
    stride = {n: BIG // t for n, t in tickets.items()}
    passv = {n: 0 for n in tickets}
    order = []
    for _ in range(quanta):
        n = min(passv, key=lambda k: (passv[k], k))
        order.append(n)
        passv[n] += stride[n]
    return order


if __name__ == "__main__":
    o = simulate({"A": 3, "B": 2, "C": 1}, 60)
    print("".join(o))
    assert (o.count("A"), o.count("B"), o.count("C")) == (30, 20, 10)
    print("ok")
