"""Turnstile FSM that records a transition log and can replay it to verify consistency."""

DELTA = {
    ("LOCKED", "coin"): "UNLOCKED",
    ("LOCKED", "push"): "LOCKED",
    ("UNLOCKED", "coin"): "UNLOCKED",
    ("UNLOCKED", "push"): "LOCKED",
}


def run(events, state="LOCKED"):
    """Return the log of (from, event, to) triples."""
    log = []
    for e in events:
        nxt = DELTA[state, e]
        log.append((state, e, nxt))
        state = nxt
    return log


def verify(log, start="LOCKED"):
    """True if the log is a valid chain of transitions starting at `start`."""
    state = start
    for a, e, b in log:
        if a != state or DELTA.get((a, e)) != b:
            return False
        state = b
    return True


if __name__ == "__main__":
    log = run(["push", "coin", "coin", "push", "push"])
    for row in log:
        print(*row)
    print("valid:", verify(log), "| tampered:", verify(log[:1] + [("LOCKED", "coin", "LOCKED")]))
