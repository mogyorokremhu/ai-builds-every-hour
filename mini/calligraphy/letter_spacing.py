"""Letter spacing: gap between stems from the counter width of 'n' (rule of equal area)."""
import sys


def gaps(n_width: float) -> dict[str, float]:
    """Suggested gaps in the same unit as the width of an 'n' counter."""
    return {"stem-stem (nn)": round(n_width, 2), "round-stem (oh)": round(n_width * 0.8, 2),
            "round-round (oo)": round(n_width * 0.65, 2), "word space": round(n_width * 2.5, 2)}


if __name__ == "__main__":
    w = float(sys.argv[1]) if len(sys.argv) > 1 else 4.0
    for k, v in gaps(w).items():
        print(f"{k}: {v}")
