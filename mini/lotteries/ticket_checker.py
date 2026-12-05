"""Check tickets against a draw and report the tier of each."""


def check(ticket, draw, bonus=None):
    hits = len(set(ticket) & set(draw))
    return hits, bonus is not None and bonus in ticket


def report(tickets, draw, bonus=None):
    lines = []
    for t in tickets:
        h, b = check(t, draw, bonus)
        lines.append(f"{sorted(t)}: {h} match{'es' if h != 1 else ''}{' + bonus' if b else ''}")
    return lines


if __name__ == "__main__":
    draw = [4, 11, 19, 25, 33, 42]
    tickets = [[4, 11, 19, 30, 31, 40], [1, 2, 3, 4, 5, 6], [4, 11, 19, 25, 33, 7]]
    print("\n".join(report(tickets, draw, bonus=7)))
