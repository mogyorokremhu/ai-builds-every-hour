"""Post tag system: delete the first m symbols, append a production for the first symbol.

Default is the classic 2-tag Collatz system: a -> bc, b -> a, c -> aaa, starting from "aaa".
Halts when the word is shorter than m or the first symbol has no rule.
"""


def run(word: str, rules: dict[str, str], m: int = 2, max_steps: int = 50) -> list[str]:
    seen = [word]
    while len(word) >= m and word[0] in rules and len(seen) <= max_steps:
        word = word[m:] + rules[word[0]]
        seen.append(word)
    return seen


if __name__ == "__main__":
    for w in run("aaa", {"a": "bc", "b": "a", "c": "aaa"}):
        print(w)
