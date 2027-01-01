"""Enhanced Fujita scale: wind speed (mph) to EF rating and typical damage."""
# (minimum mph, rating, typical damage)
SCALE = [(201, "EF5", "incredible: strong frames swept away"), (166, "EF4", "devastating: houses levelled"),
         (136, "EF3", "severe: well-built walls destroyed"), (111, "EF2", "considerable: roofs torn off houses"),
         (86, "EF1", "moderate: roofs peeled"), (65, "EF0", "light: branches broken")]


def rating(mph: float) -> tuple[str, str]:
    for low, name, text in SCALE:
        if mph >= low:
            return name, text
    return "below EF0", "no scale rating"


if __name__ == "__main__":
    assert rating(60)[0] == "below EF0"
    assert rating(90)[0] == "EF1" and rating(200)[0] == "EF4" and rating(210)[0] == "EF5"
    for v in (70, 95, 120, 150, 180, 210):
        print(v, *rating(v))
