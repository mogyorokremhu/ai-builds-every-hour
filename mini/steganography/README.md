# steganography

Hiding messages in plain sight, each file self-contained and runnable (self-checks under `__main__`).

- `zero_width.py` — hide text in invisible zero-width Unicode characters.
- `whitespace_stego.py` — hide bits in trailing spaces/tabs at line ends.
- `lsb_image.py` — least-significant-bit embedding in a PPM image.
- `null_cipher.py` — message hidden in the first letters of innocent-looking words.
- `bacon_cipher_text.py` — Bacon's cipher: bits carried by upper/lower case letters.
- `pixel_parity.py` — bits stored as byte parity in a carrier buffer.
- `capitalization_stego.py` — hides bits in letter case (lower = 0, upper = 1).
- `punctuation_stego.py` — hides bits in sentence terminators (`.` vs `!`).
- `double_space_stego.py` — hides bits in single vs double spaces between words.
