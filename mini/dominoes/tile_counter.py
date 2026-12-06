"""Count tiles in a double-n set by property (doubles, blanks, pips)."""


def stats(n: int) -> dict:
    ts = [(a, b) for a in range(n + 1) for b in range(a, n + 1)]
    return {
        "tiles": len(ts),
        "doubles": sum(a == b for a, b in ts),
        "with_blank": sum(a == 0 for a, b in ts),
        "total_pips": sum(a + b for a, b in ts),
    }


if __name__ == "__main__":
    for n in (6, 9, 12):
        s = stats(n)
        print(n, s)
        assert s["tiles"] == (n + 1) * (n + 2) // 2
        assert s["doubles"] == n + 1
        assert s["with_blank"] == n + 1
        assert s["total_pips"] == n * (n + 1) * (n + 2) // 2
    print("ok")
