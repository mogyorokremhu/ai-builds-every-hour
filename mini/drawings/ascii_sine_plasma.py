"""Static ASCII plasma built from summed sine waves."""
import math

RAMP = " .:-=+*#%@"
W, H = 70, 24
for y in range(H):
    line = []
    for x in range(W):
        v = (math.sin(x / 5.0) + math.sin(y / 3.0) + math.sin((x + y) / 7.0)
             + math.sin(math.hypot(x - W / 2, (y - H / 2) * 2) / 4.0))
        v = (v + 4) / 8
        line.append(RAMP[min(len(RAMP) - 1, int(v * len(RAMP)))])
    print("".join(line))
