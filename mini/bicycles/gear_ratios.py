"""Bicycle gear table: ratio, gear inches and speed at a given cadence."""
import math

def table(chainrings, cogs, wheel_in=27.0, rpm=90):
    rows = []
    for f in chainrings:
        for r in cogs:
            ratio = f / r
            gi = ratio * wheel_in
            kmh = ratio * wheel_in * math.pi * 0.0254 * rpm * 60 / 1000
            rows.append((f, r, ratio, gi, kmh))
    return rows

if __name__ == "__main__":
    print("front rear ratio gear\" km/h@90rpm")
    for f, r, ra, gi, kmh in table([34, 50], [11, 15, 21, 28]):
        print(f"{f:5d} {r:4d} {ra:5.2f} {gi:5.1f} {kmh:6.1f}")
