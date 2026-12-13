"""Score a pinball ball's path through bumpers, with a combo multiplier that decays."""
from dataclasses import dataclass


@dataclass
class Scorer:
    base: int = 100
    multiplier: int = 1
    max_multiplier: int = 8
    total: int = 0
    idle: float = 0.0

    def hit(self, bumper_value: int = 1) -> int:
        """Register a bumper hit; returns points awarded and raises the multiplier."""
        points = self.base * bumper_value * self.multiplier
        self.total += points
        self.multiplier = min(self.multiplier + 1, self.max_multiplier)
        self.idle = 0.0
        return points

    def tick(self, dt: float, decay_after: float = 2.0) -> None:
        """Advance time; the multiplier drops back to 1 after decay_after idle seconds."""
        self.idle += dt
        if self.idle >= decay_after:
            self.multiplier = 1


if __name__ == "__main__":
    s = Scorer()
    assert s.hit() == 100 and s.hit() == 200 and s.hit(3) == 900
    assert s.total == 1200 and s.multiplier == 4
    s.tick(1.0)
    assert s.multiplier == 4
    s.tick(1.5)
    assert s.multiplier == 1
    for _ in range(20):
        s.hit()
    assert s.multiplier == 8
    print(f"total after combo run: {s.total}")
    print("ok")
