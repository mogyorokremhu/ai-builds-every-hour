"""PageRank as the stationary distribution of a random-surfer Markov chain."""


def pagerank(links: dict[str, list[str]], d: float = 0.85, iters: int = 100) -> dict[str, float]:
    nodes = sorted(set(links) | {t for ts in links.values() for t in ts})
    n = len(nodes)
    rank = {v: 1 / n for v in nodes}
    for _ in range(iters):
        new = {v: (1 - d) / n for v in nodes}
        for v in nodes:
            outs = links.get(v) or nodes  # dangling node jumps anywhere
            share = d * rank[v] / len(outs)
            for t in outs:
                new[t] += share
        rank = new
    return rank


if __name__ == "__main__":
    web = {"a": ["b", "c"], "b": ["c"], "c": ["a"], "d": ["c"]}
    r = pagerank(web)
    for k, v in sorted(r.items(), key=lambda kv: -kv[1]):
        print(f"{k}: {v:.4f}")
    assert abs(sum(r.values()) - 1) < 1e-9
    assert max(r, key=r.get) == "c" and min(r, key=r.get) == "d"
    print("ok")
