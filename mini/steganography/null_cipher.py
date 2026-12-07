"""Null cipher: hide a message as the first letter of each word in innocent-looking text."""
import random

WORDS = {}
for w in ("apple above arrive bright blue bake cat calm cool dawn deep dance eager easy "
          "fine field fast green gentle go happy hill hum idle into iron jolly joy just "
          "keen kind kite lake light low moon mild many neat night nice open orange old "
          "pale pond plain quiet quick quilt river rain road soft sun sand tall tree tide "
          "under up use vast view warm wind wide yellow yard young zero zest zone").split():
    WORDS.setdefault(w[0], []).append(w)


def encode(secret: str, seed: int = 0) -> str:
    rng = random.Random(seed)
    letters = [c for c in secret.lower() if c in WORDS]
    return " ".join(rng.choice(WORDS[c]) for c in letters)


def decode(text: str) -> str:
    return "".join(w[0] for w in text.split())


if __name__ == "__main__":
    cover = encode("hidden message")
    print(cover)
    assert decode(cover) == "hiddenmessage"
    print("ok")
