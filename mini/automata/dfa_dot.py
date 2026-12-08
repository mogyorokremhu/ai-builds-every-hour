"""Emit a DFA as Graphviz DOT text (merges parallel edges into one label)."""
from collections import defaultdict


def to_dot(delta, start, accept, name="dfa"):
    grouped = defaultdict(list)
    for (s, c), t in sorted(delta.items()):
        grouped[(s, t)].append(c)
    lines = [f"digraph {name} {{", "  rankdir=LR;", '  __s [shape=point];', f"  __s -> {start};"]
    states = {s for s, _ in delta} | set(delta.values())
    for s in sorted(states):
        lines.append(f"  {s} [shape={'doublecircle' if s in accept else 'circle'}];")
    for (s, t), cs in grouped.items():
        lines.append(f'  {s} -> {t} [label="{",".join(cs)}"];')
    lines.append("}")
    return "\n".join(lines)


if __name__ == "__main__":
    d = {(0, "0"): 0, (0, "1"): 1, (1, "0"): 1, (1, "1"): 0}
    print(to_dot(d, 0, {1}, "odd_ones"))
