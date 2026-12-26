"""Compare two numbers rod by rod: which rods differ and which one decides the order."""


def digits(n: int, rods: int) -> list[int]:
    return [int(c) for c in str(n).zfill(rods)]


def compare(a: int, b: int, rods: int = 8) -> dict:
    da, db = digits(a, rods), digits(b, rods)
    diff = [i for i in range(rods) if da[i] != db[i]]
    first = diff[0] if diff else None
    order = 0 if first is None else (1 if da[first] > db[first] else -1)
    return {"a": da, "b": db, "differing_rods": diff, "deciding_rod": first, "order": order}


def show(a: int, b: int, rods: int = 8) -> None:
    r = compare(a, b, rods)
    sign = {1: ">", -1: "<", 0: "=="}[r["order"]]
    print(f"{a} {sign} {b}")
    print("  A:", " ".join(map(str, r["a"])))
    print("  B:", " ".join(map(str, r["b"])))
    mark = ["^" if i in r["differing_rods"] else " " for i in range(rods)]
    print("    " + " ".join(mark))
    if r["deciding_rod"] is not None:
        print(f"  rod {r['deciding_rod'] + 1} from the left decides")


if __name__ == "__main__":
    for x, y in [(12345, 12399), (500, 499), (77, 77)]:
        show(x, y)
    assert compare(500, 499)["order"] == 1
    assert compare(5, 5)["deciding_rod"] is None
    assert compare(1, 2, 3)["deciding_rod"] == 2
    print("ok")
