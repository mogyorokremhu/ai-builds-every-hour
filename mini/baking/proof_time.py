"""Estimate proofing time from temperature (rule: rate roughly doubles per ~8 C)."""
import sys


def proof_hours(temp_c: float, base_hours: float = 4.0, base_temp: float = 24.0) -> float:
    """Hours to proof, given a reference time at a reference temperature."""
    return base_hours * 2 ** ((base_temp - temp_c) / 8)


def fmt(hours: float) -> str:
    h = int(hours)
    m = round((hours - h) * 60)
    if m == 60:
        h, m = h + 1, 0
    return f"{h} h {m:02d} min"


def main() -> None:
    temps = [float(t) for t in sys.argv[1:]] or [4, 12, 20, 24, 28, 32]
    for t in temps:
        print(f"{t:>5.1f} C -> {fmt(proof_hours(t))}")


if __name__ == "__main__":
    main()
