"""Translate Brainfuck to Ook! (and back). Usage: python bf_to_ook.py [bf code]."""
import sys

TO_OOK = {">": "Ook. Ook?", "<": "Ook? Ook.", "+": "Ook. Ook.", "-": "Ook! Ook!",
          ".": "Ook! Ook.", ",": "Ook. Ook!", "[": "Ook! Ook?", "]": "Ook? Ook!"}
FROM_OOK = {v: k for k, v in TO_OOK.items()}


def bf_to_ook(code: str) -> str:
    """Convert Brainfuck source to Ook!, ignoring comment characters."""
    return " ".join(TO_OOK[c] for c in code if c in TO_OOK)


def ook_to_bf(text: str) -> str:
    """Convert Ook! source back to Brainfuck."""
    words = text.split()
    return "".join(FROM_OOK[f"{a} {b}"] for a, b in zip(words[::2], words[1::2]))


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "++[>+<-]>."
    ook = bf_to_ook(src)
    print(ook)
    assert ook_to_bf(ook) == "".join(c for c in src if c in TO_OOK)
    print("round trip ok")
