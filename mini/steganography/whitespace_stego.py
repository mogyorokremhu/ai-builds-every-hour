"""Hide bits in trailing whitespace (space = 0, tab = 1) at the end of text lines."""


def hide(lines: list[str], secret: str) -> list[str]:
    bits = "".join(f"{b:08b}" for b in secret.encode("utf-8")) + "00000000"
    if len(bits) > len(lines):
        raise ValueError(f"need {len(bits)} lines, got {len(lines)}")
    out = []
    for i, line in enumerate(lines):
        line = line.rstrip(" \t")
        if i < len(bits):
            line += "\t" if bits[i] == "1" else " "
        out.append(line)
    return out


def reveal(lines: list[str]) -> str:
    bits = ""
    for line in lines:
        if line.endswith("\t"):
            bits += "1"
        elif line.endswith(" "):
            bits += "0"
        else:
            break
    data = bytearray()
    for i in range(0, len(bits) - 7, 8):
        byte = int(bits[i:i + 8], 2)
        if byte == 0:
            break
        data.append(byte)
    return data.decode("utf-8", errors="replace")


if __name__ == "__main__":
    cover = [f"line {n} of an innocent file" for n in range(40)]
    stego = hide(cover, "hi!")
    assert reveal(stego) == "hi!"
    assert reveal(cover) == ""
    print("hidden and recovered:", reveal(stego))
