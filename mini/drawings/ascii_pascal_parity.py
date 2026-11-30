"""Pascal's triangle with odd entries drawn as '#' (Sierpinski pattern)."""
ROWS = 32
row = [1]
for n in range(ROWS):
    print(" " * (ROWS - n) + " ".join("#" if v % 2 else "." for v in row))
    row = [1] + [row[i] + row[i + 1] for i in range(len(row) - 1)] + [1]
