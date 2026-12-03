"""Detect cycles in a functional graph (Floyd's tortoise and hare)."""


def find_cycle(f, x0):
    """Return (mu, lam): start index and length of the cycle of x0, f(x0), ..."""
    tort, hare = f(x0), f(f(x0))
    while tort != hare:
        tort, hare = f(tort), f(f(hare))
    mu, tort = 0, x0
    while tort != hare:
        tort, hare = f(tort), f(hare)
        mu += 1
    lam, hare = 1, f(tort)
    while tort != hare:
        hare = f(hare)
        lam += 1
    return mu, lam


if __name__ == "__main__":
    print(find_cycle(lambda x: (x * x + 1) % 255, 3))
    print(find_cycle(lambda x: (x + 7) % 20, 0))
