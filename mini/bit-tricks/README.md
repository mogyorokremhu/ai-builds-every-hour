# bit-tricks

Bit manipulation toys, standard library only.

- `popcount_tricks.py` — popcount (loop and SWAR), power-of-two, lowest set bit, bit reversal, with self-checks.
- `gray_code.py` — Gray code encode/decode table that verifies one-bit-per-step (`python gray_code.py 5`).
- `bitset_sieve.py` — prime sieve that uses a single Python int as its bit array.
- `gosper_hack.py` — Gosper's hack: enumerate all n-bit values with exactly k set bits.
- `xorshift_rng.py` — xorshift32/64 generators with a bit-balance check.
- `parity_tricks.py` — parity via loop/fold plus Hamming(7,4) syndrome decoding.
- `bit_permutations.py` — next same-popcount permutation and submask enumeration.
- `bit_matrix.py` — 8x8 bit matrix in one 64-bit int: transpose and rotate.
- `bit_run_lengths.py` — longest run of ones, run count, leading/trailing zeros.
- `bit_interleave.py` — Morton/Z-order codes: spread, compact, encode, decode.
- `bit_set_ops.py` — sets as bitmasks, submask enumeration, subset-sum DP in one int.
- `bit_swar_bytes.py` — SWAR zero-byte detection, broadcast and lane-safe byte addition.
- `bit_reverse.py` — reverse bits by loop and 32-bit mask swaps; FFT bit-reversal order.
- `bit_next_pow2.py` — power-of-two test, round up/down, lowest set bit, floor log2.
- `bit_saturating.py` — wrapping vs saturating add/sub and signed overflow detection.
- `bit_hamming_distance.py` — Hamming distance, nearest codeword, bit-flip balls, code minimum distance.
- `bit_twos_complement.py` — two's complement: sign conversion, negate, branchless abs, sign extension.
- `bit_bloom_filter.py` — Bloom filter whose bit array is one Python int.
- `bit_rotate.py` — rotate left/right and byte swap at any width.
- `bit_isolate.py` — isolate/clear/smear lowest and highest set bits.
- `bit_count_ranges.py` — count set bits over a range in O(log n).
- `bit_fenwick.py` — Fenwick tree driven by x & -x: point update, prefix and range sums.
- `bit_xor_tricks.py` — XOR swap, single number, missing number, two singles.
- `bit_shift_arith.py` — shift/add multiply, Russian peasant, restoring division, div by 3.
- `bit_gray_ops.py` — Gray-code increment without converting back, plus the ruler sequence.
- `bit_subset_sum_mask.py` — subset-sum enumeration over bitmasks using the lowest-bit recurrence.
- `bit_popcount_table.py` — popcount lookup table by recurrence, 32-bit popcount from a 16-bit table.
- `bit_lsb_dp.py` — Held-Karp TSP over bitmask subsets, checked against brute force.
- `bit_trie_xor.py` — binary trie for the maximum XOR pair.
- `bit_gf2_solve.py` — GF(2) Gaussian elimination with rows packed into ints.
- `bit_carryless.py` — carry-less GF(2) multiply, polynomial remainder, CRC-8 and the AES field product.
- `bit_branchless.py` — branchless min/max/select/sign on 32-bit values, checked on random pairs.
