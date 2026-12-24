"""Print a table of parabolic sag for several spans and rope weights."""


def sag(span_m: float, tension_n: float, w_n_per_m: float) -> float:
    """Parabolic approximation: s = w*L^2 / (8*T)."""
    return w_n_per_m * span_m ** 2 / (8 * tension_n)


if __name__ == "__main__":
    w = 0.4 * 9.81  # 0.4 kg/m steel cable
    print("span   T=5kN   T=10kN  T=20kN")
    for span in (10, 20, 40, 80):
        print(f"{span:4d} " + " ".join(f"{sag(span, t, w) * 100:6.1f}cm" for t in (5000, 10000, 20000)))
