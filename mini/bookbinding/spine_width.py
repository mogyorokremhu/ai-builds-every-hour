"""Estimate spine width from page count, paper thickness and board."""
import sys


def spine_mm(pages: int, paper_micron: float = 100.0, board_mm: float = 2.0,
             swell: float = 1.1) -> float:
    leaves = pages / 2
    return round(leaves * paper_micron / 1000 * swell + 2 * board_mm, 1)


if __name__ == "__main__":
    pages = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    print(f"{pages} pages -> spine about {spine_mm(pages)} mm")
