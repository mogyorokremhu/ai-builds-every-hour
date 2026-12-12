"""Traffic light controller as a table-driven state machine with timed transitions."""

TABLE = {
    "GREEN": (4, "YELLOW"),
    "YELLOW": (1, "RED"),
    "RED": (3, "RED_AMBER"),
    "RED_AMBER": (1, "GREEN"),
}


def run(ticks, state="RED"):
    """Yield (tick, state) for each tick, switching when a state's duration elapses."""
    left = TABLE[state][0]
    for t in range(ticks):
        yield t, state
        left -= 1
        if left == 0:
            state = TABLE[state][1]
            left = TABLE[state][0]


if __name__ == "__main__":
    for t, s in run(14):
        print(f"{t:2d} {s}")
