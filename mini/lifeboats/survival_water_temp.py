"""Rough survival time of a person in the water, by temperature (Hayward-style bands)."""

# (max water temp in C, expected hours until exhaustion/unconsciousness, upper bound)
BANDS = [(0.3, 0.25), (4.5, 1.0), (10.0, 3.0), (15.5, 6.0), (21.0, 12.0)]

def survival_hours(temp_c: float, lifejacket: bool = True) -> float:
    """Approximate hours; warm water (>21 C) returns 24 as 'a day or more'."""
    for limit, hours in BANDS:
        if temp_c <= limit:
            return hours * (1.0 if lifejacket else 0.6)
    return 24.0 * (1.0 if lifejacket else 0.6)

def cold_shock_window_min(temp_c: float) -> float:
    """First minutes are the dangerous cold-shock gasp window below ~15 C."""
    return 3.0 if temp_c < 15 else 0.0

if __name__ == "__main__":
    for t in (2, 8, 14, 18, 25):
        print(f"{t:>2} C: ~{survival_hours(t):.1f} h with jacket, {survival_hours(t, False):.1f} h without")
