"""Recursive subset-sum: count and list subsets of a list that hit a target."""


def subsets_with_sum(nums: list[int], target: int) -> list[list[int]]:
    """All subsets (in input order) whose elements add up to target."""
    if not nums:
        return [[]] if target == 0 else []
    head, rest = nums[0], nums[1:]
    without = subsets_with_sum(rest, target)
    with_head = [[head] + s for s in subsets_with_sum(rest, target - head)]
    return with_head + without


if __name__ == "__main__":
    found = subsets_with_sum([3, 34, 4, 12, 5, 2], 9)
    print(found)
    assert sorted(map(sorted, found)) == [[2, 3, 4], [4, 5]]
