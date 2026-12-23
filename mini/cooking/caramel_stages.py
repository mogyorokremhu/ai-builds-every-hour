"""Sugar syrup stages by temperature in Celsius."""
STAGES = [(110, "thread"), (116, "soft ball"), (121, "firm ball"), (130, "hard ball"),
          (143, "soft crack"), (154, "hard crack"), (170, "caramel")]


def stage(temp_c: float) -> str:
    result = "below thread"
    for limit, name in STAGES:
        if temp_c >= limit:
            result = name
    return result


if __name__ == "__main__":
    for t in (105, 118, 135, 160, 175):
        print(t, stage(t))
