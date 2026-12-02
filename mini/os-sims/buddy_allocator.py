"""Buddy memory allocator with split and coalesce. Usage: python buddy_allocator.py"""
from __future__ import annotations


class Buddy:
    def __init__(self, order: int):
        self.order = order
        self.free: dict[int, set[int]] = {k: set() for k in range(order + 1)}
        self.free[order].add(0)
        self.used: dict[int, int] = {}

    def alloc(self, size: int) -> int | None:
        k = max(0, (size - 1).bit_length())
        j = next((x for x in range(k, self.order + 1) if self.free[x]), None)
        if j is None:
            return None
        addr = min(self.free[j])
        self.free[j].remove(addr)
        while j > k:
            j -= 1
            self.free[j].add(addr + (1 << j))
        self.used[addr] = k
        return addr

    def release(self, addr: int) -> None:
        k = self.used.pop(addr)
        while k < self.order and (addr ^ (1 << k)) in self.free[k]:
            self.free[k].remove(addr ^ (1 << k))
            addr = min(addr, addr ^ (1 << k))
            k += 1
        self.free[k].add(addr)

    def __str__(self) -> str:
        return " ".join(f"{1 << k}:{sorted(v)}" for k, v in self.free.items() if v) or "full"


if __name__ == "__main__":
    b = Buddy(6)  # 64 units
    a, c, d = b.alloc(10), b.alloc(5), b.alloc(20)
    print("allocated", a, c, d, "->", b)
    b.release(a); b.release(c); print("freed a,c ->", b)
    b.release(d); print("freed d ->", b)
