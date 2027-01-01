"""Anchoring two boats: minimum spacing so swing circles do not overlap."""


def min_spacing(rode_a_m: float, rode_b_m: float, depth_m: float, margin_m: float = 5.0) -> float:
    ra = max(rode_a_m ** 2 - depth_m ** 2, 0.0) ** 0.5
    rb = max(rode_b_m ** 2 - depth_m ** 2, 0.0) ** 0.5
    return ra + rb + margin_m


def main() -> None:
    for rode in (20, 30, 45):
        print(f"two boats, {rode} m rode each, 5 m deep: keep {min_spacing(rode, rode, 5):5.1f} m apart")
    assert min_spacing(30, 30, 5) > min_spacing(20, 20, 5)


if __name__ == "__main__":
    main()
