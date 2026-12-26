"""Toy model of a top that spins until friction drains its spin: omega(t) = w0 - k*t."""


def sleep_duration(w0_rps: float, decel_rps2: float, wobble_at_rps: float = 4.0) -> tuple[float, float]:
    """Return (seconds until it starts to wobble, seconds until it stops)."""
    return (w0_rps - wobble_at_rps) / decel_rps2, w0_rps / decel_rps2


if __name__ == "__main__":
    for w0 in (15, 30, 60):
        wob, stop = sleep_duration(w0, 0.9)
        print(f"launch {w0:2d} rev/s: sleeps {wob:5.1f}s, wobbles, falls at {stop:5.1f}s")
