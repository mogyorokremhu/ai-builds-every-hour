"""Convert between map-grid references (e.g. 'C4') and (col, row), and find the neighbours."""
import string

def to_cell(ref: str) -> tuple[int, int]:
    return string.ascii_uppercase.index(ref[0].upper()), int(ref[1:]) - 1

def to_ref(col: int, row: int) -> str:
    return f"{string.ascii_uppercase[col]}{row + 1}"

def neighbours(ref: str, cols: int = 8, rows: int = 8) -> list[str]:
    c, r = to_cell(ref)
    return [to_ref(c + dc, r + dr) for dr in (-1, 0, 1) for dc in (-1, 0, 1)
            if (dc or dr) and 0 <= c + dc < cols and 0 <= r + dr < rows]

if __name__ == "__main__":
    print(neighbours("A1"), neighbours("D4"))
