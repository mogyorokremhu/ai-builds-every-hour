"""Query-string parser: percent-decoding, '+' as space, repeated keys, and a[b][c] / a[] nesting."""
import re


def unquote(s: str) -> str:
    from urllib.parse import unquote_to_bytes
    return unquote_to_bytes(s.replace("+", " ")).decode("utf-8", "replace")


def parse_qs(qs: str) -> dict:
    out: dict = {}
    for pair in filter(None, qs.lstrip("?").split("&")):
        k, _, v = pair.partition("=")
        k, v = unquote(k), unquote(v)
        m = re.match(r"^([^\[]+)((?:\[[^\]]*\])*)$", k)
        if not m or not m.group(2):
            out[k] = out[k] + [v] if isinstance(out.get(k), list) else ([out[k], v] if k in out else v)
            continue
        keys = [m.group(1)] + re.findall(r"\[([^\]]*)\]", m.group(2))
        node = out
        for a, b in zip(keys, keys[1:]):
            node = node.setdefault(a, [] if b == "" else {})
        last = keys[-1]
        if last == "":
            node.append(v)
        else:
            node[last] = v
    return out


if __name__ == "__main__":
    print(parse_qs("a=1&b=hello+world&c=%E2%82%AC&x[y][z]=5&l[]=1&l[]=2&k=1&k=2"))
