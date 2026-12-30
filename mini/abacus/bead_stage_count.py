"""Count how many rods are in each state (empty, light, heavy) when a number is set."""

def rod_states(n: int):
    """For each digit: 'empty' (0), 'light' (1-4, earth beads only), 'heavy' (5-9, heaven bead down)."""
    out = []
    for ch in str(n):
        d = int(ch)
        out.append("empty" if d == 0 else "light" if d < 5 else "heavy")
    return out

def stage_count(n: int):
    states = rod_states(n)
    return {k: states.count(k) for k in ("empty", "light", "heavy")}

if __name__ == "__main__":
    c = stage_count(5086312)
    print(c)
    assert c == {"empty": 1, "light": 3, "heavy": 3}
    assert stage_count(0) == {"empty": 1, "light": 0, "heavy": 0}
    print("ok")
