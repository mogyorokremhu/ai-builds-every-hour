"""Binary trie that finds the maximum XOR of any two numbers in a list."""


def max_xor(nums: list[int]) -> int:
    bits = max(nums).bit_length() or 1
    root: dict = {}
    for n in nums:
        node = root
        for i in range(bits - 1, -1, -1):
            node = node.setdefault(n >> i & 1, {})
    best = 0
    for n in nums:
        node, cur = root, 0
        for i in range(bits - 1, -1, -1):
            want = 1 - (n >> i & 1)
            if want in node:
                cur |= 1 << i
                node = node[want]
            else:
                node = node[1 - want]
        best = max(best, cur)
    return best


if __name__ == "__main__":
    data = [3, 10, 5, 25, 2, 8]
    print(max_xor(data))
    assert max_xor(data) == max(a ^ b for a in data for b in data) == 28
