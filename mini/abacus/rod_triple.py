"""Triple a number on the rods: multiply each rod by 3, then ripple carries from the right."""


def triple(rods: list[int], log: list[str] | None = None) -> list[int]:
    out = [d * 3 for d in rods]
    for i in range(len(out) - 1, -1, -1):
        if out[i] >= 10:
            carry, out[i] = divmod(out[i], 10)
            if i == 0:
                out.insert(0, carry)
            else:
                out[i - 1] += carry
            if log is not None:
                log.append(f"rod {i}: carry {carry} left")
    return out


if __name__ == "__main__":
    log: list[str] = []
    r = triple([4, 7, 8], log)
    print(r, *log, sep="\n")
    assert int("".join(map(str, r))) == 478 * 3
    assert triple([9, 9, 9]) == [2, 9, 9, 7]
    assert triple([0]) == [0]
    print("ok")
