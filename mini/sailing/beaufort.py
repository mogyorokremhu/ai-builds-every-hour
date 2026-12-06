"""Beaufort scale lookup: wind speed -> force, description, sail advice."""
import sys

SCALE = [  # (max knots, force, name, advice)
    (1, 0, "Calm", "Motor or drift"),
    (3, 1, "Light air", "Full main and genoa"),
    (6, 2, "Light breeze", "Full sail"),
    (10, 3, "Gentle breeze", "Full sail, ideal cruising"),
    (16, 4, "Moderate breeze", "Full sail, consider first reef"),
    (21, 5, "Fresh breeze", "First reef, smaller headsail"),
    (27, 6, "Strong breeze", "Second reef"),
    (33, 7, "Near gale", "Third reef or storm jib"),
    (40, 8, "Gale", "Heave to or seek shelter"),
    (47, 9, "Strong gale", "Storm canvas only"),
    (55, 10, "Storm", "Bare poles, drogue"),
    (63, 11, "Violent storm", "Survival tactics"),
    (999, 12, "Hurricane", "Survival tactics"),
]


def force_for(knots: float) -> tuple[int, str, str]:
    for top, f, name, adv in SCALE:
        if knots <= top:
            return f, name, adv
    raise ValueError("unreachable")


def main(argv: list[str]) -> None:
    speeds = [float(a) for a in argv] or [0, 5, 12, 18, 25, 35, 50, 70]
    for s in speeds:
        f, name, adv = force_for(s)
        print(f"{s:5.1f} kn  F{f:<2} {name:<16} {adv}")


if __name__ == "__main__":
    main(sys.argv[1:])
