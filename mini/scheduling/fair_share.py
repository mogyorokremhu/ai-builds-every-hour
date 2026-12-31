"""Fair-share scheduling: CPU split equally between users, then between each user's processes.

Run: python fair_share.py
"""


def fair_share(users: dict[str, list[str]], total_ticks: int) -> dict[str, int]:
    """Give each tick to the process with the least usage of the least-used user."""
    used = {p: 0 for ps in users.values() for p in ps}
    user_used = {u: 0 for u in users}
    for _ in range(total_ticks):
        u = min(users, key=lambda x: (user_used[x], x))
        p = min(users[u], key=lambda x: (used[x], x))
        used[p] += 1
        user_used[u] += 1
    return used


if __name__ == "__main__":
    r = fair_share({"alice": ["a1"], "bob": ["b1", "b2", "b3"]}, 12)
    print(r)
    assert r["a1"] == 6 and r["b1"] + r["b2"] + r["b3"] == 6
    assert max(r["b1"], r["b2"], r["b3"]) - min(r["b1"], r["b2"], r["b3"]) <= 1
    print("ok")
