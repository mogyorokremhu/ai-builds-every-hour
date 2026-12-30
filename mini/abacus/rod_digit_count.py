"""Count how many rods a number occupies and how many are zero (rods left untouched in the middle)."""


def rod_usage(n: int) -> dict[str, int]:
    digits = str(abs(n))
    zeros = digits.count("0")
    return {"rods": len(digits), "zero_rods": zeros, "used_rods": len(digits) - zeros}


if __name__ == "__main__":
    assert rod_usage(1002003) == {"rods": 7, "zero_rods": 4, "used_rods": 3}
    assert rod_usage(0) == {"rods": 1, "zero_rods": 1, "used_rods": 0}
    assert rod_usage(-45)["rods"] == 2
    print(rod_usage(907005))
    print("ok")
