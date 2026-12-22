"""Shadow puppet screen: project a 2D silhouette polygon from a lamp onto a wall and print its width."""


def project(points, lamp_dist: float, wall_dist: float):
    """Scale factor wall_dist/lamp_dist applies to x coordinates of points at lamp_dist from lamp."""
    k = wall_dist / lamp_dist
    return [(x * k, y * k) for x, y in points]


def width(points) -> float:
    xs = [p[0] for p in points]
    return max(xs) - min(xs)


if __name__ == "__main__":
    puppet = [(0, 0), (0.3, 0), (0.3, 0.6), (0.15, 0.8), (0, 0.6)]
    for lamp in (3.0, 2.0, 1.0):
        s = project(puppet, lamp, 4.0)
        print("lamp %.1fm -> shadow width %.2fm" % (lamp, width(s)))
