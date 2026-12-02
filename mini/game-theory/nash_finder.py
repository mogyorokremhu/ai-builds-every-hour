"""Find pure-strategy Nash equilibria of a 2-player bimatrix game."""


def pure_nash(A, B):
    """A[i][j], B[i][j] = row/column player payoffs. Returns list of (i, j)."""
    rows, cols = len(A), len(A[0])
    out = []
    for i in range(rows):
        for j in range(cols):
            if A[i][j] == max(A[k][j] for k in range(rows)) and B[i][j] == max(B[i][k] for k in range(cols)):
                out.append((i, j))
    return out


if __name__ == "__main__":
    games = {
        "Prisoner's dilemma": ([[3, 0], [5, 1]], [[3, 5], [0, 1]]),
        "Battle of the sexes": ([[2, 0], [0, 1]], [[1, 0], [0, 2]]),
        "Matching pennies": ([[1, -1], [-1, 1]], [[-1, 1], [1, -1]]),
        "Stag hunt": ([[4, 0], [3, 3]], [[4, 3], [0, 3]]),
    }
    for name, (A, B) in games.items():
        print(f"{name}: {pure_nash(A, B) or 'no pure equilibrium'}")
