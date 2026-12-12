"""Viterbi decoding for a tiny weather/activity hidden Markov model."""
STATES = ["Rainy", "Sunny"]
START = {"Rainy": 0.6, "Sunny": 0.4}
TRANS = {"Rainy": {"Rainy": 0.7, "Sunny": 0.3}, "Sunny": {"Rainy": 0.4, "Sunny": 0.6}}
EMIT = {"Rainy": {"walk": 0.1, "shop": 0.4, "clean": 0.5},
        "Sunny": {"walk": 0.6, "shop": 0.3, "clean": 0.1}}


def viterbi(obs):
    """Return (best probability, most likely hidden state path)."""
    v = [{s: START[s] * EMIT[s][obs[0]] for s in STATES}]
    back = []
    for o in obs[1:]:
        row, ptr = {}, {}
        for s in STATES:
            p, prev = max((v[-1][r] * TRANS[r][s], r) for r in STATES)
            row[s], ptr[s] = p * EMIT[s][o], prev
        v.append(row)
        back.append(ptr)
    p, last = max((v[-1][s], s) for s in STATES)
    path = [last]
    for ptr in reversed(back):
        path.append(ptr[path[-1]])
    return p, path[::-1]


if __name__ == "__main__":
    obs = ["walk", "shop", "clean", "clean", "walk"]
    p, path = viterbi(obs)
    print("observations:", obs)
    print("best path   :", path, f"(p={p:.6f})")
