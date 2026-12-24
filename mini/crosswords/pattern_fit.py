"""Find words that fit a crossword pattern such as 'C_T_R'."""
WORDS = ["castle", "cater", "cutter", "cigar", "crater", "cider", "cedar", "coder", "color", "cuter", "eager", "enter"]


def fits(pattern: str, word: str) -> bool:
    return len(pattern) == len(word) and all(p == "_" or p == w for p, w in zip(pattern.lower(), word.lower()))


def candidates(pattern: str, words: list[str] = WORDS) -> list[str]:
    return [w for w in words if fits(pattern, w)]


def crossing_letters(pattern_a: str, pattern_b: str, ia: int, ib: int, words: list[str] = WORDS) -> list[tuple[str, str]]:
    """Pairs (a, b) whose letters agree at the crossing (index ia in a, ib in b)."""
    return [(a, b) for a in candidates(pattern_a, words) for b in candidates(pattern_b, words) if a[ia] == b[ib]]


if __name__ == "__main__":
    print(candidates("C_T_R"))
    print(crossing_letters("C____", "_E___", 1, 0)[:5])
