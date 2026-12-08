"""Rough bite-likelihood score from pressure trend, moon phase, temperature and time of day (0-100)."""
import math

def score(pressure_trend_hpa_3h: float, moon_age_days: float, water_c: float, hour: int, ideal_c: float = 16) -> int:
    pressure = 20 if -3 <= pressure_trend_hpa_3h <= -0.5 else 12 if abs(pressure_trend_hpa_3h) < 0.5 else 6
    phase = abs(math.cos(math.pi * moon_age_days / 14.765))  # strongest at new/full moon
    moon = 20 * phase
    temp = 30 * max(0.0, 1 - abs(water_c - ideal_c) / 12)
    twilight = 30 * max(math.exp(-((hour - 6) ** 2) / 6), math.exp(-((hour - 19) ** 2) / 6))
    return round(pressure + moon + temp + twilight)

if __name__ == "__main__":
    for h in (6, 12, 19, 23):
        print(f"{h:02d}:00 -> {score(-1.5, 0, 15, h)}/100")
    print("stormy noon, half moon:", score(6, 7.4, 4, 12))
