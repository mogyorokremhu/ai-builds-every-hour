"""Autolyse planner: split flour/water for the rest period and list the timeline."""
import sys


def plan(flour: float, hydration: float, autolyse_pct: float = 80.0, rest_min: int = 30) -> dict:
    """Return autolyse water/flour and the water held back for later."""
    water = flour * hydration / 100
    af = flour * autolyse_pct / 100
    aw = min(water, af * hydration / 100 * 1.0)
    return {"autolyse_flour": round(af, 1), "autolyse_water": round(aw, 1),
            "held_back_water": round(water - aw, 1), "rest_min": rest_min}


if __name__ == "__main__":
    f = float(sys.argv[1]) if len(sys.argv) > 1 else 500
    h = float(sys.argv[2]) if len(sys.argv) > 2 else 72
    for k, v in plan(f, h).items():
        print(f"{k:>16}: {v}")
