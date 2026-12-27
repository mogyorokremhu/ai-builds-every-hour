"""Stag hunt: risk dominance vs payoff dominance, with the mixed-equilibrium threshold."""
# Payoffs (row, col): both stag = 4,4; stag vs hare = 0,3; both hare = 3,3.
A = [[4, 0], [3, 3]]  # row player's payoffs


def mixed_threshold() -> float:
    """Probability the opponent hunts stag that makes the row player indifferent."""
    return (A[1][1] - A[0][1]) / ((A[0][0] - A[0][1]) - (A[1][0] - A[1][1]))


def best_response(p_stag: float) -> str:
    stag = p_stag * A[0][0] + (1 - p_stag) * A[0][1]
    hare = p_stag * A[1][0] + (1 - p_stag) * A[1][1]
    return "stag" if stag > hare else "hare" if hare > stag else "either"


if __name__ == "__main__":
    t = mixed_threshold()
    print(f"indifference at p(stag) = {t:.3f}")
    for p in (0.0, 0.5, t, 0.9, 1.0):
        print(f"opponent p={p:.2f} -> best response: {best_response(p)}")
