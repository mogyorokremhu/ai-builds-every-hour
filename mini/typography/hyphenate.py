"""Naive vowel/consonant hyphenation and greedy line wrapping with hyphens."""
import sys

VOWELS = set("aeiouy")


def syllables(word: str) -> list[str]:
    """Split a word after each vowel group when followed by a consonant+vowel."""
    out, cur = [], ""
    for i, ch in enumerate(word):
        cur += ch
        nxt = word[i + 1:i + 3]
        if (ch.lower() in VOWELS and len(nxt) == 2 and nxt[0].lower() not in VOWELS
                and nxt[1].lower() in VOWELS):
            out.append(cur)
            cur = ""
    if cur:
        out.append(cur)
    return out


def wrap(text: str, width: int) -> list[str]:
    lines, line = [], ""
    for word in text.split():
        cand = (line + " " + word).strip()
        if len(cand) <= width:
            line = cand
            continue
        parts, head = syllables(word), ""
        for p in parts[:-1]:
            if len(line) + 1 + len(head) + len(p) + 1 <= width:
                head += p
            else:
                break
        if head and line:
            lines.append(line + " " + head + "-")
            line = word[len(head):]
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


if __name__ == "__main__":
    sample = "Typographic refinement requires considerable patience and wonderful attention"
    for ln in wrap(" ".join(sys.argv[1:]) or sample, 24):
        print(ln)
