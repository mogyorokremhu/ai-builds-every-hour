"""Group digits in pairs from the right (as used for square roots) and show the rod layout."""


def pairs(n: int) -> list[str]:
    s = str(n)
    if len(s) % 2:
        s = "0" + s
    return [s[i:i + 2] for i in range(0, len(s), 2)]


def layout(n: int) -> str:
    return " | ".join(" ".join(p) for p in pairs(n))


if __name__ == "__main__":
    for n in (5, 144, 20736, 1234567):
        print(f"{n:>8}: {layout(n)}")
    assert pairs(144) == ["01", "44"]
    assert pairs(20736) == ["02", "07", "36"]
    assert "".join(pairs(1234567)).lstrip("0") == "1234567"
    print("ok")
