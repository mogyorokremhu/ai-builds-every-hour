"""Digit sum and digital root of a number read off the rods, one rod per step."""


def digit_sum_steps(n: int) -> list[str]:
    steps = []
    while n >= 10:
        digits = [int(c) for c in str(n)]
        steps.append(f"{' + '.join(map(str, digits))} = {sum(digits)}")
        n = sum(digits)
    steps.append(f"digital root = {n}")
    return steps


if __name__ == "__main__":
    for line in digit_sum_steps(98765):
        print(line)
