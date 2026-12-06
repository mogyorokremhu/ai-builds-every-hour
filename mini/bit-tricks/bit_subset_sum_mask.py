"""Meet-in-the-middle-free subset enumeration with bitmasks: count subsets with a given sum."""
from itertools import combinations


def subsets_with_sum(nums: list[int], target: int) -> list[int]:
    """Return bitmasks of subsets summing to target, using lowbit DP over masks."""
    n = len(nums)
    sums = [0] * (1 << n)
    out = []
    for m in range(1 << n):
        if m:
            low = m & -m
            sums[m] = sums[m ^ low] + nums[low.bit_length() - 1]
        if sums[m] == target:
            out.append(m)
    return out


if __name__ == "__main__":
    nums = [3, 34, 4, 12, 5, 2]
    masks = subsets_with_sum(nums, 9)
    brute = sum(1 for r in range(len(nums) + 1) for c in combinations(nums, r) if sum(c) == 9)
    assert len(masks) == brute
    for m in masks:
        print(f"{m:06b}", [nums[i] for i in range(len(nums)) if m >> i & 1])
