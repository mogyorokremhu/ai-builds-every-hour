"""Quoted-printable (RFC 2045) encoder/decoder checked against the stdlib."""
import quopri


def encode(data: bytes) -> str:
    out, line = [], ""
    for b in data:
        if b == 10:
            out.append(line)
            line = ""
            continue
        tok = chr(b) if (33 <= b <= 126 and b != 61) or b == 32 else f"={b:02X}"
        if len(line) + len(tok) > 75:
            out.append(line + "=")
            line = ""
        line += tok
    out.append(line)
    return "\n".join(out)


def decode(text: str) -> bytes:
    text = text.replace("=\n", "")
    out, i = bytearray(), 0
    while i < len(text):
        if text[i] == "=":
            out.append(int(text[i + 1:i + 3], 16))
            i += 3
        else:
            out.append(ord(text[i]))
            i += 1
    return bytes(out)


if __name__ == "__main__":
    sample = "Héllo = wörld, ünïcode ✓".encode() * 4
    enc = encode(sample)
    assert decode(enc) == sample
    assert quopri.decodestring(enc.encode()) == sample
    print(enc)
