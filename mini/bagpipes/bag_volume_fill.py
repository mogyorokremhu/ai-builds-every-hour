"""How many breaths fill a bag from slack to playing pressure."""


def breaths_to_fill(bag_litres: float = 4.0, slack_fraction: float = 0.3, breath_litres: float = 0.8, leak_per_breath: float = 0.05) -> int:
    """Count blowpipe breaths needed to go from slack_fraction full to 100%, with leak losses per breath."""
    level = bag_litres * slack_fraction
    n = 0
    net = breath_litres - leak_per_breath
    if net <= 0:
        raise ValueError("breaths do not outpace the leak")
    while level < bag_litres:
        level += net
        n += 1
    return n


if __name__ == "__main__":
    for slack in (0.0, 0.3, 0.6, 0.9):
        print(f"start {slack:.0%} full: {breaths_to_fill(slack_fraction=slack)} breaths")
    assert breaths_to_fill(4, 0.0, 1.0, 0.0) == 4
    assert breaths_to_fill(4, 1.0) == 0
