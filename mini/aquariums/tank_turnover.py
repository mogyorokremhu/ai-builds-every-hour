"""Filter turnover: flow rate needed per tank volume and the real rate after clogging."""


def turnover_per_hour(flow_lph: float, volume_l: float) -> float:
    """How many times per hour the whole tank passes through the filter."""
    return flow_lph / volume_l


def effective_flow(rated_lph: float, head_m: float = 1.0, clogged: float = 0.0) -> float:
    """Rated flow reduced by head height (about 10% per 0.5 m) and media clogging (0-1)."""
    return rated_lph * max(0.0, 1 - 0.2 * head_m) * (1 - clogged)


def needed_rating(volume_l: float, target_turnover: float = 5.0, clogged: float = 0.25) -> float:
    """Rated flow to buy so a partly clogged filter still hits the target."""
    return volume_l * target_turnover / ((1 - clogged) * 0.8)


if __name__ == "__main__":
    print(f"300 L/h in 80 L: {turnover_per_hour(300, 80):.1f}x per hour")
    print(f"Effective flow of a 600 L/h filter, 25% clogged: {effective_flow(600, 1.0, 0.25):.0f} L/h")
    print(f"Buy at least {needed_rating(120):.0f} L/h for a 120 L tank")
