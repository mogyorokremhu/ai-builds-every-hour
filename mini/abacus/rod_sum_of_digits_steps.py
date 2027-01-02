"""Repeated digit sum (digital root) with each pass shown, as read off the rods."""


def digital_root_steps(n: int) -> list[int]:
    steps = [n]
    while steps[-1] >= 10:
        steps.append(sum(int(c) for c in str(steps[-1])))
    return steps


if __name__ == "__main__":
    print(digital_root_steps(98765))
    assert digital_root_steps(98765) == [98765, 35, 8]
    assert digital_root_steps(7) == [7]
    assert digital_root_steps(999) == [999, 27, 9]
    assert digital_root_steps(123456789)[-1] == 9
    print("ok")
