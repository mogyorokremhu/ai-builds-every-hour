"""Score a loaf from 1-5 ratings and give a hint on what to change."""
import sys

HINTS = {"crust": "bake hotter/longer with steam", "crumb": "raise hydration or fold gently",
         "rise": "extend proof or strengthen starter", "flavor": "cold-retard overnight"}


def score(ratings: dict[str, int]) -> tuple[float, str]:
    avg = sum(ratings.values()) / len(ratings)
    worst = min(ratings, key=ratings.get)
    return round(avg, 2), HINTS.get(worst, "keep notes")


if __name__ == "__main__":
    vals = [int(x) for x in sys.argv[1:5]] or [4, 3, 5, 2]
    r = dict(zip(["crust", "crumb", "rise", "flavor"], vals))
    avg, hint = score(r)
    print(f"average {avg}/5 — try: {hint}")
