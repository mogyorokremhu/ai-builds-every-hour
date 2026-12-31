"""Tell parity and divisibility by 2, 4, 5, 8 from the lowest rods only."""


def tests(n: int) -> dict[int, bool]:
    s = str(n).zfill(3)
    last1, last2, last3 = int(s[-1]), int(s[-2:]), int(s[-3:])
    return {2: last1 % 2 == 0, 4: last2 % 4 == 0, 5: last1 in (0, 5), 8: last3 % 8 == 0}


if __name__ == "__main__":
    for n in (0, 8, 16, 125, 1000, 7, 12345678):
        t = tests(n)
        assert all(t[k] == (n % k == 0) for k in t), n
        print(n, [k for k, v in t.items() if v])
    print("ok")
