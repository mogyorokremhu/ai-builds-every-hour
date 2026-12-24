"""1-D heat conduction in a rod (explicit finite differences) with an ASCII profile."""


def step(temps: list[float], alpha: float) -> list[float]:
    """One explicit step; ends are held fixed. Stable for alpha <= 0.5."""
    if alpha > 0.5:
        raise ValueError("alpha must be <= 0.5 for stability")
    new = temps[:]
    for i in range(1, len(temps) - 1):
        new[i] = temps[i] + alpha * (temps[i - 1] - 2 * temps[i] + temps[i + 1])
    return new


def main() -> None:
    rod = [0.0] + [0.0] * 18 + [100.0]
    for n in range(1, 401):
        rod = step(rod, 0.4)
        if n in (10, 100, 400):
            bars = "".join(" .:-=+*#%@"[min(9, int(t / 10.01))] for t in rod)
            print(f"t={n:3d} [{bars}]")


if __name__ == "__main__":
    main()
