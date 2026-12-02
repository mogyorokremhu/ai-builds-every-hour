"""Encode text as Unicode braille (grade 1, letters, digits, basic punctuation) and decode it back."""
import sys

LETTERS = {c: d for c, d in zip("abcdefghijklmnopqrstuvwxyz", [
    "1", "12", "14", "145", "15", "124", "1245", "125", "24", "245",
    "13", "123", "134", "1345", "135", "1234", "12345", "1235", "234", "2345",
    "136", "1236", "2456", "1346", "13456", "1356"])}
PUNCT = {",": "2", ";": "23", ":": "25", ".": "256", "!": "235", "?": "236", "-": "36", "'": "3"}
NUMSIGN = "3456"
CAPSIGN = "6"


def cell(dots: str) -> str:
    """Return the braille character for a string of dot numbers like '125'."""
    return chr(0x2800 + sum(1 << (int(d) - 1) for d in dots))


def encode(text: str) -> str:
    out, in_num = [], False
    for ch in text:
        if ch.isdigit():
            if not in_num:
                out.append(cell(NUMSIGN))
                in_num = True
            out.append(cell(LETTERS["jabcdefghi"[int(ch)]]))
            continue
        in_num = False
        if ch == " ":
            out.append(chr(0x2800))
        elif ch.isalpha() and ch.lower() in LETTERS:
            if ch.isupper():
                out.append(cell(CAPSIGN))
            out.append(cell(LETTERS[ch.lower()]))
        elif ch in PUNCT:
            out.append(cell(PUNCT[ch]))
    return "".join(out)


def decode(braille: str) -> str:
    rev = {cell(d): c for c, d in LETTERS.items()}
    rev_p = {cell(d): c for c, d in PUNCT.items()}
    out, num, cap = [], False, False
    for b in braille:
        if b == chr(0x2800):
            out.append(" "); num = cap = False
        elif b == cell(NUMSIGN):
            num = True
        elif b == cell(CAPSIGN):
            cap = True
        elif b in rev:
            c = rev[b]
            if num and c in "abcdefghij":
                out.append(str("jabcdefghi".index(c)))
            else:
                out.append(c.upper() if cap else c)
            cap = False
        elif b in rev_p:
            out.append(rev_p[b]); num = False
    return "".join(out)


if __name__ == "__main__":
    msg = " ".join(sys.argv[1:]) or "Hello, World 2026!"
    enc = encode(msg)
    print(enc)
    print(decode(enc))
    assert decode(enc).lower() == msg.lower()
