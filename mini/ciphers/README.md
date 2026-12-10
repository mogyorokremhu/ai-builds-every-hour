# ciphers

Classic ciphers, each a runnable stdlib-only script.

- `caesar.py` — Caesar shift with a frequency-scored brute-force `crack`.
- `vigenere.py` — Vigenère polyalphabetic cipher (non-letters skip the key).
- `rail_fence.py` — rail fence zigzag transposition, encrypt and decrypt.
- `atbash.py` — Atbash mirror-alphabet cipher (self-inverse).
- `playfair.py` — Playfair digraph cipher with 5x5 key square (`-d` decrypts).
- `morse.py` — Morse code encoder/decoder (`-d` decodes).
- `affine.py` — affine cipher (a·x+b mod 26), validates a is coprime with 26 (`-d` decrypts).
- `bacon.py` — Bacon's A/B five-bit letter encoding and decoding.
- `columnar.py` — columnar transposition with keyword column ordering (`-d` decrypts).
- `scytale.py` — scytale rod transposition with padding (`-d` decrypts).
- `polybius.py` — Polybius square digit-pair encoding, I/J merged (`-d` decodes).
- `xor_cipher.py` — repeating-key XOR with hex output (`-d` decrypts).
- `rot47.py` — ROT47 over printable ASCII (self-inverse).
- `beaufort.py` — Beaufort cipher (K−P mod 26), self-reciprocal.
- `autokey.py` — Autokey cipher, plaintext extends the key (`-d` decrypts).
- `rot_n.py` — ROT-N with any shift; `-b` brute-forces all 26 (`-d` decrypts).
- `keyword_cipher.py` — keyword-mixed substitution alphabet (`-d` decrypts).
- `frequency_attack.py` — breaks Caesar by chi-squared letter-frequency scoring.
- `porta.py` — Porta cipher, reciprocal with 13 alphabets (same command encrypts and decrypts).
- `running_key.py` — running-key cipher using a long text as the key (`-d` decrypts).
- `railroad_check.py` — index of coincidence and key-length guesser for Vigenère ciphertext.
- `hill.py` — 2x2 Hill matrix cipher mod 26 (`-d` decrypts, key via four integers).
- `nihilist.py` — Nihilist cipher: Polybius coordinates added to a keyword's (`-d` decrypts).
- `homophonic.py` — homophonic substitution giving frequent letters several numeric symbols.
- `four_square.py` — four-square digraph cipher with two keyed squares (`-d` decrypts).
- `gronsfeld.py` — Gronsfeld cipher, Vigenère with a numeric key (`-d` decrypts).
- `bifid.py` — Bifid cipher, fractionated Polybius coordinates (`-d` decrypts).
- `trifid.py` — Trifid cipher, 3x3x3 cube coordinates fractionated by period (`-d` decrypts).
- `vernam.py` — Vernam one-time pad over A–Z with pad generator (`-d` decrypts).
- `chaocipher.py` — Byrne's Chaocipher with two evolving alphabets (`-d` decrypts).
- `adfgvx.py` — WWI ADFGVX cipher: 6x6 square fractionation plus columnar transposition (`-d` decrypts).
- `two_square.py` — horizontal two-square digraph cipher with two keyed 5x5 squares (`-d` decrypts).
- `straddling_checkerboard.py` — straddling checkerboard turning letters into 1–2 digit codes (`-d` decrypts).
- `pigpen_text.py` — Pigpen/Freemason cipher as text tokens like G5, G5., X1 (`-d` decodes).
- `alberti.py` — simplified Alberti cipher disk, inner alphabet slid by a key letter (`-d` decrypts).
- `base_xx.py` — Base16/32/64/85 codecs in one script (`-d` decodes); encoding, not secrecy.
