"""Golden-section search for a 1D unimodal minimum."""
import math

PHI = (math.sqrt(5) - 1) / 2


def golden(f, a, b, tol=1e-8):
    c, d = b - PHI * (b - a), a + PHI * (b - a)
    fc, fd = f(c), f(d)
    while abs(b - a) > tol:
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - PHI * (b - a)
            fc = f(c)
        else:
            a, c, fc = c, d, fd
            d = a + PHI * (b - a)
            fd = f(d)
    return (a + b) / 2


def main() -> None:
    x = golden(lambda t: (t - 2) ** 2 + 1, -10, 10)
    print(f"min of (t-2)^2+1 at t={x:.6f}")
    x = golden(math.cos, 2, 5)
    print(f"min of cos on [2,5] at t={x:.6f} (pi={math.pi:.6f})")


if __name__ == "__main__":
    main()
