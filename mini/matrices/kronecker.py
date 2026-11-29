"""Kronecker product, vec operator and Hadamard product."""


def kron(a, b):
    """Kronecker product of two matrices."""
    return [
        [x * y for x in ra for y in rb]
        for ra in a
        for rb in b
    ]


def hadamard(a, b):
    """Element-wise product of equally sized matrices."""
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        raise ValueError("shape mismatch")
    return [[x * y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def vec(a):
    """Stack columns into one list."""
    return [a[i][j] for j in range(len(a[0])) for i in range(len(a))]


if __name__ == "__main__":
    k = kron([[1, 2], [3, 4]], [[0, 1], [1, 0]])
    assert k == [[0, 1, 0, 2], [1, 0, 2, 0], [0, 3, 0, 4], [3, 0, 4, 0]]
    assert hadamard([[1, 2], [3, 4]], [[5, 6], [7, 8]]) == [[5, 12], [21, 32]]
    assert vec([[1, 2], [3, 4]]) == [1, 3, 2, 4]
    for r in k:
        print(r)
    print("ok")
