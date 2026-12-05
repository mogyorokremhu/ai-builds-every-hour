"""Pedigree collapse: how many distinct ancestors when cousins marry?"""


def theoretical(gen: int) -> int:
    return 2 ** gen


def distinct_in_generation(gen: int, shared_couples: int = 1) -> int:
    """Distinct ancestors in one generation when the parents are first cousins.

    They share one great-grandparent couple, so from generation 3 on each shared
    couple's line is counted twice and 2 * 2**(gen-3) slots are duplicates."""
    slots = 2 ** gen
    if gen >= 3:
        slots -= shared_couples * 2 * 2 ** (gen - 3)
    return slots


if __name__ == "__main__":
    for g in (2, 3, 4, 6, 8, 10):
        print(f"gen {g:>2}: expected {theoretical(g):>5}, first-cousin parents -> {distinct_in_generation(g):>5} distinct")
