"""Indentation-based outline parser (like YAML-lite / Python blocks): text -> nested tree -> text."""


def parse(text: str, indent: int = 2) -> list[dict]:
    root: dict = {"text": "", "children": []}
    stack = [(-1, root)]
    for n, raw in enumerate(text.splitlines(), 1):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        spaces = len(raw) - len(raw.lstrip(" "))
        if "\t" in raw[:spaces + 1] or spaces % indent:
            raise ValueError(f"line {n}: bad indentation")
        depth = spaces // indent
        if depth > stack[-1][0] + 1:
            raise ValueError(f"line {n}: indented too deeply")
        while stack[-1][0] >= depth:
            stack.pop()
        node = {"text": raw.strip(), "children": []}
        stack[-1][1]["children"].append(node)
        stack.append((depth, node))
    return root["children"]


def dump(tree: list[dict], indent: int = 2, level: int = 0) -> str:
    out = []
    for node in tree:
        out.append(" " * (indent * level) + node["text"])
        if node["children"]:
            out.append(dump(node["children"], indent, level + 1))
    return "\n".join(out)


def paths(tree: list[dict], prefix: tuple = ()) -> list[tuple]:
    """Every leaf as a path of ancestor texts."""
    res = []
    for node in tree:
        p = prefix + (node["text"],)
        res.extend(paths(node["children"], p) if node["children"] else [p])
    return res


if __name__ == "__main__":
    src = "fruit\n  apple\n    red\n    green\n  pear\n# note\nveg\n  kale\n"
    t = parse(src)
    assert [n["text"] for n in t] == ["fruit", "veg"]
    assert dump(t) == src.replace("# note\n", "").rstrip("\n")
    assert paths(t) == [("fruit", "apple", "red"), ("fruit", "apple", "green"),
                        ("fruit", "pear"), ("veg", "kale")]
    for bad in ("a\n   b", "a\n    b", "a\n\tb"):
        try:
            parse(bad)
            raise SystemExit("accepted bad indent")
        except ValueError:
            pass
    print("indent_tree_parser ok")
