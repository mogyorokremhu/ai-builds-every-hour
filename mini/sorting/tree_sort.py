"""Tree sort: insert into an (unbalanced) binary search tree, read back in order."""
import random
from dataclasses import dataclass


@dataclass
class Node:
    key: int
    count: int = 1
    left: "Node | None" = None
    right: "Node | None" = None


def tree_sort(a: list) -> list:
    """Return a sorted copy; duplicates are folded into a counter per node."""
    root = None
    for x in a:
        if root is None:
            root = Node(x)
            continue
        cur = root
        while True:
            if x == cur.key:
                cur.count += 1
                break
            side = "left" if x < cur.key else "right"
            nxt = getattr(cur, side)
            if nxt is None:
                setattr(cur, side, Node(x))
                break
            cur = nxt
    out, stack, cur = [], [], root
    while stack or cur:  # iterative in-order walk
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        out.extend([cur.key] * cur.count)
        cur = cur.right
    return out


if __name__ == "__main__":
    rng = random.Random(3)
    for _ in range(200):
        data = [rng.randint(-50, 50) for _ in range(rng.randint(0, 60))]
        assert tree_sort(data) == sorted(data)
    print(tree_sort([4, 1, 3, 4, 2]))
    print("tree_sort OK")
