"""Check that a shaft tie-up/treadling/threading draft yields the intended pattern rows."""


def draft_rows(threading: list[int], tieup: dict[int, set[int]], treadling: list[int]) -> list[str]:
    """Row string per pick: '#' where warp thread is raised. Shafts are 1-based."""
    rows = []
    for tread in treadling:
        raised = tieup[tread]
        rows.append("".join("#" if shaft in raised else "." for shaft in threading))
    return rows


if __name__ == "__main__":
    threading = [1, 2, 3, 4] * 3
    tieup = {1: {1, 2}, 2: {2, 3}, 3: {3, 4}, 4: {4, 1}}
    for row in draft_rows(threading, tieup, [1, 2, 3, 4]):
        print(row)
