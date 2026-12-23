"""Suggested resting time for cooked meat, by cut and weight."""
REST_MIN_PER_KG = {"steak": 5, "chicken": 15, "roast beef": 20, "pork roast": 20, "turkey": 25}


def rest_minutes(cut: str, kg: float) -> int:
    """Minutes to rest: scales with weight, never under 5 minutes."""
    return max(5, round(REST_MIN_PER_KG[cut] * kg))


if __name__ == "__main__":
    for cut in REST_MIN_PER_KG:
        print(f"{cut}: {rest_minutes(cut, 2)} min for 2 kg")
