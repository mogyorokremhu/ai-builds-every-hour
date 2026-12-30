"""Duty cycle and energy use of a flashing light from its characteristic."""


def duty_cycle(on_s: float, period_s: float) -> float:
    """Fraction of the period the lamp is lit."""
    return on_s / period_s


def main() -> None:
    chars = {"Fl 5s (0.5s flash)": (0.5, 5), "Fl(2) 10s (2 x 0.4s)": (0.8, 10),
             "Iso 4s": (2, 4), "Oc 6s (4.5s lit)": (4.5, 6)}
    for name, (on, per) in chars.items():
        d = duty_cycle(on, per)
        print(f"{name:22s} duty {d * 100:5.1f}%  lamp-hours/day {d * 24:5.2f}")


if __name__ == "__main__":
    main()
