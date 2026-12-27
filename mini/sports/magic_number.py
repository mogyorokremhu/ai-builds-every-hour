"""Magic number: wins/points needed to clinch a title or playoff spot.

magic = games_in_season + 1 - wins_leader - losses_chaser
"""


def magic_number(games: int, leader_wins: int, chaser_losses: int) -> int:
    """Combined leader wins + chaser losses needed to clinch (<= 0 means clinched)."""
    return games + 1 - leader_wins - chaser_losses


def clinch_report(table: dict[str, tuple[int, int]], games: int) -> dict[str, int]:
    """For each team, magic number vs the best of the rest. table[team] = (wins, losses)."""
    out = {}
    for team, (w, _) in table.items():
        rivals = [(tw, tl) for t, (tw, tl) in table.items() if t != team]
        best = max(rivals, key=lambda r: r[0])
        out[team] = games + 1 - w - best[1]
    return out


if __name__ == "__main__":
    t = {"Lions": (95, 50), "Bears": (88, 57), "Owls": (70, 75)}
    for team, m in clinch_report(t, 162).items():
        print(f"{team:6} magic number {m}")
