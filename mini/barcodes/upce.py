"""UPC-E: compress a UPC-A (number system 0/1) to 8 digits, and expand it back."""
import sys


def check_digit(upca11: str) -> int:
    odd = sum(int(c) for c in upca11[0::2])
    even = sum(int(c) for c in upca11[1::2])
    return (10 - (odd * 3 + even) % 10) % 10


def compress(upca: str) -> str | None:
    """12-digit UPC-A -> 8-digit UPC-E, or None if it cannot be zero-suppressed."""
    if len(upca) != 12 or not upca.isdigit() or upca[0] not in "01":
        return None
    if int(upca[11]) != check_digit(upca[:11]):
        raise ValueError("bad UPC-A check digit")
    ns, mfr, prod = upca[0], upca[1:6], upca[6:11]
    if mfr[2] in "012" and mfr[3:] == "00" and prod[:2] == "00":
        body = mfr[:2] + prod[2:] + mfr[2]
    elif mfr[3:] == "00" and prod[:3] == "000":
        body = mfr[:3] + prod[3:] + "3"
    elif mfr[4] == "0" and prod[:4] == "0000":
        body = mfr[:4] + prod[4] + "4"
    elif prod[4] in "56789" and prod[:4] == "0000":
        body = mfr + prod[4]
    else:
        return None
    return ns + body + upca[11]


def expand(upce: str) -> str:
    """8-digit UPC-E -> 12-digit UPC-A."""
    if len(upce) != 8 or not upce.isdigit() or upce[0] not in "01":
        raise ValueError("need 8 digits starting with 0 or 1")
    ns, d, chk = upce[0], upce[1:7], upce[7]
    last = d[5]
    if last in "012":
        mfr, prod = d[:2] + last + "00", "00" + d[2:5]
    elif last == "3":
        mfr, prod = d[:3] + "00", "000" + d[3:5]
    elif last == "4":
        mfr, prod = d[:4] + "0", "0000" + d[4]
    else:
        mfr, prod = d[:5], "0000" + last
    out = ns + mfr + prod + chk
    if int(chk) != check_digit(out[:11]):
        raise ValueError("bad check digit")
    return out


if __name__ == "__main__":
    for a in sys.argv[1:] or ["042100005264", "012345000058", "036000291452"]:
        e = compress(a)
        print(a, "->", e, "->", expand(e) if e else "(not compressible)")
