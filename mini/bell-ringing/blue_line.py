"""Draw the 'blue line' of one bell through a touch as ASCII."""


def blue_line(rows: list[tuple[int, ...]], bell: int) -> str:
    """One text line per row; the bell is '*', others '.'."""
    out = []
    for r in rows:
        out.append("".join("*" if b == bell else "." for b in r))
    return "\n".join(out)


if __name__ == "__main__":
    from hunting_positions import plain_hunt_rows

    print(blue_line(plain_hunt_rows(6), 2))
