# compression

Tiny lossless compression algorithms, each self-contained with a round-trip demo.

- `rle.py` — run-length encoding (count+char).
- `huffman.py` — Huffman prefix codes built with a heap.
- `lzw.py` — LZW dictionary compression.
- `delta.py` — delta encoding of integer sequences.
- `bwt.py` — Burrows-Wheeler transform and inverse.
- `lz77.py` — LZ77 sliding-window (offset, length, char) triples.
- `mtf.py` — move-to-front transform (pairs well with BWT).
- `lz78.py` — LZ78 phrase dictionary, (index, char) pairs.
- `golomb.py` — Golomb-Rice coding of small integers.
- `arithmetic.py` — arithmetic coding with exact fractions.
- `elias.py` — Elias gamma and delta universal integer codes.
- `shannon_fano.py` — Shannon-Fano prefix codes by recursive splitting.
- `lzss.py` — LZSS: literals vs (offset, length) matches with a minimum match size.
- `varint.py` — LEB128 varints with ZigZag for signed integers.
- `entropy.py` — Shannon entropy and the order-0 size lower bound.
- `bpe.py` — byte-pair encoding: learn and apply pair merges.
- `canonical_huffman.py` — rebuild a Huffman prefix code from code lengths alone.
- `bitpack.py` — fixed-width bit packing of small integers.
- `fibonacci_code.py` — Fibonacci/Zeckendorf universal code with a "11" terminator.
- `rice_adaptive.py` — adaptive Rice coding driven by a running mean.
- `dictionary_ratio.py` — zlib/bz2/lzma compression ratios on synthetic inputs.
