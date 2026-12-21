"""Pascal's calculator: decimal wheels with a carry lever that propagates to the next wheel."""


class Pascaline:
    def __init__(self, wheels: int = 6) -> None:
        self.wheels = [0] * wheels  # index 0 is the units wheel

    def dial(self, wheel: int, steps: int) -> None:
        """Turn one wheel by `steps` clicks; the carry lever advances the next wheel on each 9 -> 0 wrap."""
        for _ in range(steps):
            self.wheels[wheel] += 1
            if self.wheels[wheel] == 10:
                self.wheels[wheel] = 0
                if wheel + 1 < len(self.wheels):
                    self.dial(wheel + 1, 1)

    def add(self, n: int) -> None:
        for place, c in enumerate(str(n)[::-1]):
            self.dial(place, int(c))

    @property
    def value(self) -> int:
        return int("".join(map(str, self.wheels[::-1])))


if __name__ == "__main__":
    p = Pascaline()
    for n in (999, 1, 4321):
        p.add(n)
        print(f"+{n:>5} -> {p.value:>6}")
