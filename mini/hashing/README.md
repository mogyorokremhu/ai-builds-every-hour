# hashing

Small hash-based algorithms, each self-contained (run from this folder, e.g. `python bloom.py`).

- `fnv.py` — FNV-1a 32/64-bit hash with known-vector checks.
- `bloom.py` — Bloom filter with sized bit array and measured false-positive rate.
- `consistent_hash.py` — consistent hashing ring with virtual nodes.
- `adler32.py` — Adler-32 checksum verified against zlib.
- `crc32.py` — table-driven CRC-32 (IEEE) verified against zlib.
- `minhash.py` — MinHash signatures estimating Jaccard similarity.
- `djb2.py` — DJB2 and SDBM string hashes with bucket-distribution check.
- `murmur3.py` — MurmurHash3 x86 32-bit with published test vectors.
- `hash_table.py` — open-addressing hash table with tombstones and resizing.
- `simhash.py` — SimHash fingerprints; similar texts have small Hamming distance.
- `jenkins.py` — Jenkins one-at-a-time hash with published vectors and avalanche check.
- `hyperloglog.py` — HyperLogLog cardinality estimator with range corrections.
- `xxhash32.py` — xxHash32 with published empty-input vectors.
- `bit_avalanche.py` — avalanche test comparing CRC32, FNV-1a and xxHash32.
- `collision_count.py` — birthday-collision counts on truncated hashes vs theory.
- `sha256.py` — SHA-256 from scratch verified against hashlib.
- `crc16_ccitt.py` — CRC-16/CCITT-FALSE bitwise and table-driven with the standard check value.
- `rolling_hash.py` — Rabin-Karp rolling hash substring search vs `str.find`.
