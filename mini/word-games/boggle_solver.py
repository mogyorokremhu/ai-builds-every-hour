"""Boggle solver: DFS over the grid with a prefix trie."""
from __future__ import annotations

DICT = """cat cart care art tear rate rear race ear are era tar rat ace act arc car scar scat
cast case east eats seat sate teas test set sat sea tea eat ate"""


def build_trie(words) -> dict:
    root: dict = {}
    for w in words:
        node = root
        for ch in w:
            node = node.setdefault(ch, {})
        node["$"] = w
    return root


def solve(grid: list[str], words, min_len: int = 3) -> list[str]:
    trie = build_trie(words)
    n, m = len(grid), len(grid[0])
    found: set[str] = set()

    def dfs(r: int, c: int, node: dict, seen: set) -> None:
        ch = grid[r][c]
        if ch not in node:
            return
        node = node[ch]
        if "$" in node and len(node["$"]) >= min_len:
            found.add(node["$"])
        seen.add((r, c))
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                nr, nc = r + dr, c + dc
                if (dr or dc) and 0 <= nr < n and 0 <= nc < m and (nr, nc) not in seen:
                    dfs(nr, nc, node, seen)
        seen.discard((r, c))

    for r in range(n):
        for c in range(m):
            dfs(r, c, trie, set())
    return sorted(found, key=lambda w: (-len(w), w))


def main() -> None:
    grid = ["cat", "ser", "tea"]
    res = solve(grid, DICT.split())
    print(res)
    assert "cat" in res and "tea" in res
    assert "cat" in res and "set" in res
    assert all(len(w) >= 3 for w in res)
    print("ok")


if __name__ == "__main__":
    main()
