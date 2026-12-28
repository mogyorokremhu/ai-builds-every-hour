"""Marble dropped on a floor: bounce heights, total travel distance and time until it stops."""
from math import sqrt

G = 9.81


def bounces(h0: float, e: float, count: int = 8):
    h = h0
    for n in range(1, count + 1):
        h *= e * e
        yield n, h


if __name__ == "__main__":
    h0, e = 1.0, 0.8
    for n, h in bounces(h0, e):
        print(f"bounce {n}: {h:.3f} m")
    r = e * e
    distance = h0 * (1 + 2 * r / (1 - r))
    time = sqrt(2 * h0 / G) * (1 + 2 * e / (1 - e))
    print(f"total distance {distance:.3f} m, comes to rest after {time:.2f} s")
