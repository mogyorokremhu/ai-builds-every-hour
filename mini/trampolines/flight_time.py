"""Hang time and flips: how many somersaults fit in one bounce."""

def hang_time(height: float, g: float = 9.81) -> float:
    """Total airtime of a jump reaching `height` above the bed."""
    return 2 * (2 * height / g) ** 0.5

def flips(height: float, rev_per_sec: float = 1.6) -> float:
    return hang_time(height) * rev_per_sec

if __name__ == "__main__":
    for h in (1.0, 2.0, 4.0, 8.0):
        print(f"{h:>4} m: {hang_time(h):.2f} s in the air, about {flips(h):.1f} somersaults")
