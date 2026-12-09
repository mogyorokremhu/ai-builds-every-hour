"""Chance of picking a pin-tumbler lock in a given number of attempts (simple binding-order model)."""
import random


def pick_success(pins: int, skill: float, tries: int, rng: random.Random) -> bool:
    """Each pin sets with probability `skill` per try; the lock opens when every pin is set at once."""
    set_pins = [False] * pins
    for _ in range(tries):
        for i in range(pins):
            if not set_pins[i] and rng.random() < skill:
                set_pins[i] = True
            elif set_pins[i] and rng.random() < 0.1:  # a set pin can drop
                set_pins[i] = False
        if all(set_pins):
            return True
    return False


def estimate(pins: int, skill: float, tries: int, trials: int = 2000, seed: int = 1) -> float:
    rng = random.Random(seed)
    return sum(pick_success(pins, skill, tries, rng) for _ in range(trials)) / trials


if __name__ == "__main__":
    for pins in (3, 5, 7):
        print(f"{pins} pins, skill 0.4, 10 tries: {estimate(pins, 0.4, 10):.0%}")
