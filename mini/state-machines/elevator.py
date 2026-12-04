"""Single-elevator state machine: IDLE / UP / DOWN / DOORS with a request queue."""


class Elevator:
    def __init__(self, floors: int = 10) -> None:
        self.floors = floors
        self.floor = 0
        self.state = "IDLE"
        self.requests: set[int] = set()

    def request(self, floor: int) -> None:
        if 0 <= floor < self.floors:
            self.requests.add(floor)

    def step(self) -> str:
        if self.floor in self.requests:
            self.requests.discard(self.floor)
            self.state = "DOORS"
        elif not self.requests:
            self.state = "IDLE"
        else:
            up = any(r > self.floor for r in self.requests)
            down = any(r < self.floor for r in self.requests)
            if self.state == "DOWN" and down or not up:
                self.state, self.floor = "DOWN", self.floor - 1
            else:
                self.state, self.floor = "UP", self.floor + 1
        return f"{self.state}@{self.floor}"


if __name__ == "__main__":
    e = Elevator()
    for f in (4, 2, 7):
        e.request(f)
    for _ in range(14):
        print(e.step())
