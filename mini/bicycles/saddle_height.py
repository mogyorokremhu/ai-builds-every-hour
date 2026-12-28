"""Saddle height from inseam using the common 0.883 (LeMond) and 1.09 (Hamley) rules."""


def saddle_height(inseam_cm, rule="lemond"):
    """Bottom-bracket centre to saddle top, in cm, along the seat tube."""
    return inseam_cm * {"lemond": 0.883, "hamley": 1.09}[rule]


if __name__ == "__main__":
    for inseam in (74, 80, 86, 92):
        print(f"inseam {inseam} cm: LeMond {saddle_height(inseam):5.1f} cm, Hamley {saddle_height(inseam, 'hamley'):5.1f} cm")
    assert saddle_height(80) < saddle_height(80, "hamley")
