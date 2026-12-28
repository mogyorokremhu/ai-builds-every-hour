"""Lucky numbers: sieve odd numbers, repeatedly deleting every k-th survivor."""


def lucky(limit: int) -> list[int]:
    nums = list(range(1, limit + 1, 2))
    i = 1
    while i < len(nums) and nums[i] <= len(nums):
        step = nums[i]
        del nums[step - 1::step]
        i += 1
    return nums


if __name__ == "__main__":
    out = lucky(100)
    assert out[:10] == [1, 3, 7, 9, 13, 15, 21, 25, 31, 33]
    print(out)
