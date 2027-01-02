"""Print a text block (argv text, "\\n" for newlines) with a vertical guide showing its longest-line column."""
import sys


def with_guide(text: str, mark: str = "|") -> str:
    lines = text.splitlines() or [""]
    width = max(len(l) for l in lines)
    out = [l.ljust(width) + " " + mark for l in lines]
    out.append("-" * width + "-+")
    out.append(f"{width} columns")
    return "\n".join(out)


if __name__ == "__main__":
    data = " ".join(sys.argv[1:]).replace("\\n", "\n") or "short\na longer line here\nmid line"
    print(with_guide(data))
