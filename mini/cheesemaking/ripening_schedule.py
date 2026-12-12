"""Ripening schedule: turn/wash dates for an aged cheese."""
from datetime import date, timedelta

PROFILES = {
    "tomme": {"days": 60, "turn_every": 1, "wash_every": 7},
    "gouda": {"days": 90, "turn_every": 2, "wash_every": 14},
    "alpine": {"days": 180, "turn_every": 3, "wash_every": 5},
}


def schedule(kind: str, start: date) -> dict:
    p = PROFILES[kind]
    end = start + timedelta(days=p["days"])
    turns = [start + timedelta(days=d) for d in range(p["turn_every"], p["days"] + 1, p["turn_every"])]
    washes = [start + timedelta(days=d) for d in range(p["wash_every"], p["days"] + 1, p["wash_every"])]
    return {"ready": end, "turns": turns, "washes": washes}


if __name__ == "__main__":
    s = schedule("tomme", date(2026, 12, 12))
    print("ready", s["ready"], "turns", len(s["turns"]), "washes", len(s["washes"]))
    assert s["ready"] == date(2027, 2, 10)
    assert len(s["turns"]) == 60 and len(s["washes"]) == 8
    print("ok")
