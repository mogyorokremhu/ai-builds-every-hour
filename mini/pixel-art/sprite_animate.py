"""Play a two-frame text sprite as a terminal animation (or print the frames with --static)."""
import sys
import time

FRAMES = [
    ["..XX..", ".XXXX.", "XX..XX", ".X..X."],
    ["..XX..", ".XXXX.", "XX..XX", "..XX.."],
]


def render(frame: list[str]) -> str:
    return "\n".join(row.replace("X", "#").replace(".", " ") for row in frame)


if __name__ == "__main__":
    if "--static" in sys.argv:
        for f in FRAMES:
            print(render(f), end="\n\n")
    else:
        for i in range(8):
            print(render(FRAMES[i % 2]), end="\n\n")
            time.sleep(0.15)
