"""Forward algorithm: likelihood of an observation sequence under a small HMM."""
STATES = ["A", "B"]
START = {"A": 0.5, "B": 0.5}
TRANS = {"A": {"A": 0.9, "B": 0.1}, "B": {"A": 0.2, "B": 0.8}}
EMIT = {"A": {"H": 0.8, "T": 0.2}, "B": {"H": 0.3, "T": 0.7}}


def forward(obs):
    """Total probability of obs, summed over all hidden paths."""
    alpha = {s: START[s] * EMIT[s][obs[0]] for s in STATES}
    for o in obs[1:]:
        alpha = {s: sum(alpha[r] * TRANS[r][s] for r in STATES) * EMIT[s][o] for s in STATES}
    return sum(alpha.values())


if __name__ == "__main__":
    for seq in ("HHHH", "TTTT", "HTHT", "HHTTHH"):
        print(f"P({seq}) = {forward(seq):.6f}")
    # sanity: probabilities of all length-3 sequences sum to 1
    from itertools import product
    print("sum over all HT^3:", round(sum(forward(s) for s in product("HT", repeat=3)), 10))
