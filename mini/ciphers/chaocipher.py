"""Chaocipher (Byrne, 1918): two evolving alphabets permuted after each letter.
Usage: python chaocipher.py [-d] "text" """
import sys

LEFT0 = "HXUCZVAMDSLKPEFJRIGTWOBNYQ"
RIGHT0 = "PTLNBQDEOYSFAVZKGJRIHWXUMC"


def chao(text: str, decrypt: bool = False, left: str = LEFT0, right: str = RIGHT0) -> str:
    L, R = list(left), list(right)
    out = []
    for ch in text.upper():
        if not ("A" <= ch <= "Z"):
            continue
        if decrypt:
            i = L.index(ch)
            out.append(R[i])
        else:
            i = R.index(ch)
            out.append(L[i])
        # permute left: rotate so index i is first, then move the 2nd letter to position 14
        L = L[i:] + L[:i]
        L = [L[0]] + L[2:14] + [L[1]] + L[14:]
        # permute right: rotate so index i is first, then shift one more, move 3rd letter to position 14
        R = R[i:] + R[:i]
        R = R[1:] + R[:1]
        R = R[:2] + R[3:14] + [R[2]] + R[14:]
    return "".join(out)


if __name__ == "__main__":
    a = sys.argv[1:]
    d = "-d" in a
    a = [x for x in a if x != "-d"]
    print(chao(a[0] if a else "WELLDONEISBETTERTHANWELLSAID", d))
