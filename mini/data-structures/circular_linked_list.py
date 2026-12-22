"""Circular singly linked list with rotate and Josephus elimination. Usage: python circular_linked_list.py"""


class Node:
    def __init__(self, v):
        self.v, self.next = v, self


class Circle:
    def __init__(self, items=()):
        self.tail = None
        for x in items:
            self.append(x)

    def append(self, v):
        n = Node(v)
        if self.tail is None:
            self.tail = n
        else:
            n.next, self.tail.next = self.tail.next, n
            self.tail = n

    def rotate(self, k=1):
        for _ in range(k):
            self.tail = self.tail.next

    def pop_front(self):
        head = self.tail.next
        if head is self.tail:
            self.tail = None
        else:
            self.tail.next = head.next
        return head.v

    def to_list(self):
        if not self.tail:
            return []
        out, n = [], self.tail.next
        while True:
            out.append(n.v)
            if n is self.tail:
                return out
            n = n.next


def josephus(n, k):
    c = Circle(range(1, n + 1))
    while True:
        c.rotate(k - 1)
        v = c.pop_front()
        if c.tail is None:
            return v


if __name__ == "__main__":
    c = Circle("abcd")
    c.rotate(2)
    assert c.to_list() == ["c", "d", "a", "b"]
    assert josephus(7, 3) == 4 and josephus(41, 3) == 31
    print("josephus(41,3) =", josephus(41, 3))
