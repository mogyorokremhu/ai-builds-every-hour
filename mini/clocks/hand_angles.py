"""Clock-hand maths: angle between hands and when the hands overlap."""
from fractions import Fraction


def hand_angle(h: int, m: int) -> float:
    """Smaller angle in degrees between hour and minute hands."""
    a = abs((h % 12) * 30 + m * 0.5 - m * 6)
    return min(a, 360 - a)


def overlap_times() -> list[str]:
    """Times in a 12-hour cycle when hour and minute hands coincide."""
    out = []
    for k in range(11):
        t = Fraction(k * 720, 11)  # minutes after 12:00
        h, rem = divmod(t, 60)
        m = int(rem)
        s = (rem - m) * 60
        out.append(f"{int(h):02d}:{m:02d}:{float(s):05.2f}")
    return out


if __name__ == "__main__":
    for h, m in [(3, 0), (6, 0), (12, 30), (9, 15), (2, 20)]:
        print(f"{h:02d}:{m:02d} -> {hand_angle(h, m):.1f} degrees")
    print("Hands overlap at:")
    for t in overlap_times():
        print("  ", t)
