"""American Soundex: encode names by sound so spelling variants share a code."""

_CODES = {c: d for d, letters in {"1": "bfpv", "2": "cgjkqsxz", "3": "dt", "4": "l", "5": "mn", "6": "r"}.items() for c in letters}


def soundex(name: str) -> str:
    """Return the 4-character Soundex code (letter + 3 digits). H and W do not break a run."""
    letters = [c for c in name.lower() if c.isalpha()]
    if not letters:
        return ""
    out = [letters[0].upper()]
    prev = _CODES.get(letters[0], "")
    for c in letters[1:]:
        code = _CODES.get(c, "")
        if code and code != prev:
            out.append(code)
        if c not in "hw":
            prev = code
        if len(out) == 4:
            break
    return "".join(out).ljust(4, "0")


if __name__ == "__main__":
    for n in ["Robert", "Rupert", "Rubin", "Ashcraft", "Tymczak", "Pfister"]:
        print(n, soundex(n))
    assert soundex("Robert") == soundex("Rupert") == "R163"
    assert soundex("Ashcraft") == "A261"
    assert soundex("Tymczak") == "T522"
    assert soundex("Pfister") == "P236"
    print("ok")
