"""Count complementary stem pairs: Watson-Crick and G-U wobble in a hairpin guess."""
PAIRS = {("A", "U"), ("U", "A"), ("G", "C"), ("C", "G"), ("G", "U"), ("U", "G")}


def stem_pairs(rna: str, loop_min: int = 3) -> int:
    """Longest stem formed by pairing the 5' end inward with the 3' end."""
    rna = rna.upper().replace("T", "U")
    n, count = len(rna), 0
    i, j = 0, n - 1
    while j - i > loop_min and (rna[i], rna[j]) in PAIRS:
        count += 1
        i += 1
        j -= 1
    return count


if __name__ == "__main__":
    assert stem_pairs("GGGAAAACCC") == 3
    assert stem_pairs("GGGAAAACCCA") == 0
    assert stem_pairs("GGAU") == 0
    print(stem_pairs("GGGAAAACCC"))
