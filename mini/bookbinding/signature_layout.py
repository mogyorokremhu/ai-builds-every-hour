"""Plan signatures for a book: pages -> sheets, blanks and folds."""
import sys


def plan(pages: int, folio_pages: int = 16) -> dict:
    """folio_pages = pages per signature (4 folio, 8 quarto, 16 octavo...)."""
    sigs, rem = divmod(pages, folio_pages)
    full = sigs
    blanks = 0
    if rem:
        full += 1
        blanks = folio_pages - rem
    return {"pages": pages, "signatures": full, "blank_pages": blanks,
            "sheets_per_signature": folio_pages // 4}


if __name__ == "__main__":
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 250
    f = int(sys.argv[2]) if len(sys.argv) > 2 else 16
    for k, v in plan(p, f).items():
        print(f"{k}: {v}")
