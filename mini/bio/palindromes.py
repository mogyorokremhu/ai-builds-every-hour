"""Find reverse-palindromic sites (sequence equals its reverse complement), e.g. restriction sites."""

COMP = str.maketrans("ACGT", "TGCA")


def revcomp(s: str) -> str:
    return s.translate(COMP)[::-1]


def find(seq: str, min_len: int = 4, max_len: int = 12):
    """Return (start, site) for every even-length reverse palindrome."""
    seq = seq.upper()
    out = []
    for n in range(min_len + min_len % 2, max_len + 1, 2):
        for i in range(len(seq) - n + 1):
            w = seq[i:i + n]
            if w == revcomp(w):
                out.append((i, w))
    return sorted(out)


if __name__ == "__main__":
    assert revcomp("GAATTC") == "GAATTC"
    assert (2, "GAATTC") in find("ATGAATTCAT")
    assert find("AAAA") == []
    print("palindromes ok")
