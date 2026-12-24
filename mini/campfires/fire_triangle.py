"""Fire triangle check: fire needs fuel, heat and oxygen; remove one and it goes out."""
from __future__ import annotations


def diagnose(fuel: bool, heat: bool, oxygen: bool) -> str:
    """Explain whether a fire burns and what to remove or add."""
    missing = [n for n, ok in (("fuel", fuel), ("heat", heat), ("oxygen", oxygen)) if not ok]
    if not missing:
        return "Burning. Remove fuel, cool it, or smother it to put it out."
    return "Out. Missing: " + ", ".join(missing) + "."


def put_out_method(method: str) -> str:
    """Which side of the triangle a method removes."""
    return {"water": "heat", "sand": "oxygen", "blanket": "oxygen", "firebreak": "fuel"}.get(method, "unknown")


if __name__ == "__main__":
    print(diagnose(True, True, True))
    print(diagnose(True, False, True))
    for m in ("water", "sand", "firebreak"):
        print(m, "removes", put_out_method(m))
