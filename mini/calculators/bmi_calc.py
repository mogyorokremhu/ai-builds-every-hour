"""BMI calculator (metric and imperial) with the standard WHO categories."""


def bmi(weight_kg: float, height_m: float) -> float:
    return weight_kg / height_m ** 2


def bmi_imperial(pounds: float, inches: float) -> float:
    return 703 * pounds / inches ** 2


def category(value: float) -> str:
    for limit, name in [(18.5, "underweight"), (25, "normal"), (30, "overweight")]:
        if value < limit:
            return name
    return "obese"


def healthy_range(height_m: float) -> tuple[float, float]:
    """Weight range in kg for BMI 18.5-24.9."""
    return 18.5 * height_m ** 2, 24.9 * height_m ** 2


if __name__ == "__main__":
    v = bmi(70, 1.75)
    lo, hi = healthy_range(1.75)
    print(f"BMI {v:.1f} ({category(v)}); healthy weight {lo:.1f}-{hi:.1f} kg")
    assert abs(bmi_imperial(154.3, 68.9) - v) < 0.1
    assert category(17) == "underweight" and category(31) == "obese"
