"""Baudot / ITA2 5-bit teleprinter code with LTRS/FIGS shift handling."""
LTRS = "\x00E\nA SIU\rDRJNFCKTZLWHYPQOBG\x00MXV\x00"
FIGS = "\x003\n- '87\r\x004\x07,!:(5+)2$6019?&\x00./;\x00"
SHIFT_L, SHIFT_F = 31, 27


def encode(text: str) -> list[int]:
    """Encode text to 5-bit codes, inserting shift codes only when the mode changes."""
    out, mode = [], None
    for ch in text.upper():
        if ch in LTRS and ch != "\x00" and (ch in " \r\n" or ch in LTRS):
            if ch in " \r\n":
                out.append(LTRS.index(ch)); continue
            if mode != "L":
                out.append(SHIFT_L); mode = "L"
            out.append(LTRS.index(ch))
        elif ch in FIGS and ch != "\x00":
            if mode != "F":
                out.append(SHIFT_F); mode = "F"
            out.append(FIGS.index(ch))
        else:
            raise ValueError(f"cannot encode {ch!r}")
    return out


def decode(codes: list[int]) -> str:
    mode, out = "L", []
    for c in codes:
        if c == SHIFT_L: mode = "L"
        elif c == SHIFT_F: mode = "F"
        else: out.append((LTRS if mode == "L" else FIGS)[c])
    return "".join(out)


if __name__ == "__main__":
    for s in ["HELLO WORLD", "ROOM 42", "A1B2"]:
        codes = encode(s)
        assert decode(codes) == s, s
        print(s, "->", " ".join(f"{c:05b}" for c in codes))
    print("ok")
