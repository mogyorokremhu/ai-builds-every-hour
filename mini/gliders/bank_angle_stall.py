"""How bank angle raises load factor and stall speed in a turn."""
import math


def load_factor(bank_deg: float) -> float:
    return 1 / math.cos(math.radians(bank_deg))


def stall_speed_in_turn(level_stall_ms: float, bank_deg: float) -> float:
    return level_stall_ms * math.sqrt(load_factor(bank_deg))


def turn_radius(speed_ms: float, bank_deg: float) -> float:
    return speed_ms ** 2 / (9.81 * math.tan(math.radians(bank_deg)))


if __name__ == "__main__":
    for b in (0, 30, 45, 60):
        print(f"bank {b:2d}°: {load_factor(b):.2f} g, stall {stall_speed_in_turn(21, b):.1f} m/s, radius {turn_radius(28, b) if b else float('inf'):.0f} m")
