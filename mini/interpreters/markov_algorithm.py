"""Markov algorithm interpreter: ordered find->replace rules; '.' marks a terminating rule."""


def parse(rules_text: str) -> list[tuple[str, str, bool]]:
    """Each line 'pat -> repl' (or 'pat ->. repl' to terminate); '#' lines are comments."""
    rules = []
    for line in rules_text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        pat, _, rest = line.partition("->")
        final = rest.startswith(".")
        rules.append((pat.strip(), rest[1:].strip() if final else rest.strip(), final))
    return rules


def run(rules_text: str, word: str, max_steps: int = 10_000) -> str:
    """Apply the first matching rule to its leftmost match until none match or a final rule fires."""
    rules = parse(rules_text)
    for _ in range(max_steps):
        for pat, repl, final in rules:
            i = word.find(pat)
            if i >= 0:
                word = word[:i] + repl + word[i + len(pat):]
                if final:
                    return word
                break
        else:
            return word
    raise RuntimeError("step limit reached")


# Unary addition: "111+11" -> "11111" (delete the plus); SORT bubbles a,b,c into order.
ADD = "+ -> \n"
SORT = """ba -> ab
ca -> ac
cb -> bc
"""

if __name__ == "__main__":
    print(run(ADD, "111+11"))
    print(run(SORT, "cabcbaab"))
    print(run("a ->. b\n", "aaa"))
