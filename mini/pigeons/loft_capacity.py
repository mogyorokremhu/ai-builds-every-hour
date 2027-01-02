"""Loft sizing: how many pigeons fit, using floor-space rules of thumb."""


def capacity(length_m, width_m, per_bird_m2=0.25, nest_boxes=0, boxes_per_pair=2):
    floor = int((length_m * width_m) / per_bird_m2)
    by_boxes = nest_boxes // boxes_per_pair * 2 if nest_boxes else floor
    return min(floor, by_boxes)


if __name__ == "__main__":
    for dims in [(2, 2), (3, 2.5), (4, 3)]:
        print(dims, "->", capacity(*dims, nest_boxes=16), "birds")
