"""Pick black or white text for a background by WCAG contrast, or nudge a colour until it passes.

Usage: python accessible_text.py [#bg] [#fg]
"""
import sys


def _lum(rgb: tuple[int, int, int]) -> float:
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (f(v / 255) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    hi, lo = sorted((_lum(a), _lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def best_text(bg: tuple[int, int, int]) -> tuple[int, int, int]:
    return max(((0, 0, 0), (255, 255, 255)), key=lambda t: contrast(bg, t))


def fix_foreground(fg: tuple[int, int, int], bg: tuple[int, int, int], target: float = 4.5) -> tuple[int, int, int]:
    """Blend ``fg`` toward the better extreme in 2% steps until contrast >= target."""
    end = best_text(bg)
    for i in range(51):
        t = i / 50
        c = tuple(round(f + (e - f) * t) for f, e in zip(fg, end))
        if contrast(c, bg) >= target:
            return c  # type: ignore[return-value]
    return end


def _p(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return int(h[:2], 16), int(h[2:4], 16), int(h[4:6], 16)


if __name__ == "__main__":
    bg = _p(sys.argv[1] if len(sys.argv) > 1 else "#777777")
    fg = _p(sys.argv[2] if len(sys.argv) > 2 else "#999999")
    print("best text:", best_text(bg), f"contrast {contrast(bg, best_text(bg)):.2f}")
    fixed = fix_foreground(fg, bg)
    print("fg", fg, f"{contrast(fg, bg):.2f} -> {fixed} {contrast(fixed, bg):.2f}")
