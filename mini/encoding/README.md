# encoding

Byte/text encodings implemented by hand, each with a self-check.

- `base64_codec.py` — Base64 encode/decode verified against the stdlib.
- `hexdump.py` — `hexdump -C` style dumper (stdin-free; pass a file path or run the demo).
- `percent_encode.py` — URL percent-encoding and decoding.
- `rot_and_atbash.py` — ROT-N (default ROT13) and Atbash letter substitutions.
- `base32_codec.py` — Base32 encode/decode verified against the stdlib.
- `morse_code.py` — Morse code encoder/decoder.
- `base85_codec.py` — Ascii85 (base85) encoder/decoder checked against the stdlib.
- `uuencode.py` — classic uuencode/uudecode with 45-byte lines.
- `varint_leb128.py` — LEB128 (unsigned/signed) varints and ZigZag.
- `base58_codec.py` — Base58 (Bitcoin alphabet) with leading-zero handling.
- `bech32_lite.py` — Bech32 (BIP-173) checksum encode/decode.
- `quoted_printable.py` — quoted-printable encoder/decoder checked against `quopri`.
- `base36_codec.py` — Base36 for integers and bytes (leading-zero safe).
- `crockford32.py` — Crockford Base32 with check symbol and I/L/O tolerance.
- `run_length.py` — run-length encoding in text and byte forms.
- `punycode.py` — Punycode (RFC 3492) with IDNA labels, checked against Python's codec.
- `bubblebabble.py` — Bubble Babble pronounceable encoding, checked against the spec vectors.
- `ascii85_z85.py` — Z85 (ZeroMQ) base85 variant with the spec test vector.
- `baudot_ita2.py` — Baudot/ITA2 5-bit teleprinter code with LTRS/FIGS shifts.
- `gray_code.py` — binary-reflected Gray code conversion and sequences.
- `manchester.py` — Manchester and differential Manchester line coding.
