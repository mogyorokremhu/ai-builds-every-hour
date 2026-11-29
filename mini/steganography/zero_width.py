"""Hide a secret message inside ordinary text using zero-width characters."""

ZERO, ONE, MARK = "​", "‌", "‍"


def hide(cover: str, secret: str) -> str:
    """Insert the secret (as invisible bits) after the first character of cover."""
    bits = "".join(f"{b:08b}" for b in secret.encode("utf-8"))
    payload = MARK + "".join(ONE if c == "1" else ZERO for c in bits) + MARK
    return cover[:1] + payload + cover[1:]


def reveal(text: str) -> str:
    """Extract a message hidden by hide(); returns '' if none is found."""
    parts = text.split(MARK)
    if len(parts) < 3:
        return ""
    bits = "".join("1" if c == ONE else "0" for c in parts[1] if c in (ZERO, ONE))
    data = bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits) - 7, 8))
    return data.decode("utf-8", errors="replace")


if __name__ == "__main__":
    stego = hide("Nothing to see here.", "meet at noon ☕")
    print(stego, "| visible length:", len(stego))
    assert reveal(stego) == "meet at noon ☕"
    assert reveal("plain text") == ""
    print("revealed:", reveal(stego))
