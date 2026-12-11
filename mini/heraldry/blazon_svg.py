"""Turn a tiny blazon like "azure a fess or" into an SVG shield (prints to stdout)."""
import sys
from tinctures import ALL, obeys_rule

PATH = "M10 10 H190 V120 Q190 200 100 240 Q10 200 10 120 Z"
SHAPES = {
    "fess": '<rect x="10" y="85" width="180" height="40" fill="{c}"/>',
    "pale": '<rect x="75" y="10" width="50" height="230" fill="{c}"/>',
    "chief": '<rect x="10" y="10" width="180" height="55" fill="{c}"/>',
    "bend": '<polygon points="10,10 50,10 190,170 190,215 150,215 10,55" fill="{c}"/>',
    "cross": '<path d="M75 10H125V80H190V125H125V240H75V125H10V80H75Z" fill="{c}"/>',
}


def blazon_to_svg(text: str) -> str:
    words = [w for w in text.lower().split() if w not in ("a", "an", "on", "a")]
    if len(words) != 3 or words[1] not in SHAPES:
        raise ValueError("expected: <field> <ordinary> <tincture>, e.g. 'azure fess or'")
    field, ordinary, charge = words[0], words[1], words[2]
    for t in (field, charge):
        if t not in ALL:
            raise ValueError(f"unknown tincture {t!r}")
    note = "" if obeys_rule(field, charge) else "<!-- breaks the rule of tincture -->"
    body = SHAPES[ordinary].format(c=ALL[charge])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 250">{note}'
            f'<defs><clipPath id="s"><path d="{PATH}"/></clipPath></defs>'
            f'<path d="{PATH}" fill="{ALL[field]}"/><g clip-path="url(#s)">{body}</g>'
            f'<path d="{PATH}" fill="none" stroke="#000" stroke-width="3"/></svg>')


if __name__ == "__main__":
    print(blazon_to_svg(" ".join(sys.argv[1:]) or "azure a fess or"))
