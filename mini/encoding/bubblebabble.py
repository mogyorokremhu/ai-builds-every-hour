"""Bubble Babble: pronounceable encoding of binary data (used for SSH key fingerprints)."""
VOWELS = "aeiouy"
CONSONANTS = "bcdfghklmnprstvzx"


def encode(data: bytes) -> str:
    seed = 1
    out = ["x"]
    for i in range(len(data) // 2 + 1):
        if i == len(data) // 2:
            if len(data) % 2:
                b = data[-1]
                out += [VOWELS[(((b >> 6) & 3) + seed) % 6], CONSONANTS[(b >> 2) & 15],
                        VOWELS[((b & 3) + seed // 6) % 6]]
            else:
                out += [VOWELS[seed % 6], "x", VOWELS[seed // 6]]
            break
        b1, b2 = data[2 * i], data[2 * i + 1]
        out += [VOWELS[(((b1 >> 6) & 3) + seed) % 6], CONSONANTS[(b1 >> 2) & 15],
                VOWELS[((b1 & 3) + seed // 6) % 6], CONSONANTS[(b2 >> 4) & 15], "-",
                CONSONANTS[b2 & 15]]
        seed = (seed * 5 + b1 * 7 + b2) % 36
    out.append("x")
    return "".join(out)


if __name__ == "__main__":
    # Known vectors from the Bubble Babble spec.
    assert encode(b"") == "xexax"
    assert encode(b"1234567890") == "xesef-disof-gytuf-katof-movif-baxux"
    assert encode(b"Pineapple") == "xigak-nyryk-humil-bosek-sonax"
    print(encode(b"hello"))
    print("ok")
