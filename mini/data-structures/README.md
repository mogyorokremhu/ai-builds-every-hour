# data-structures

Classic data structures from scratch, standard library only. Each file runs a small demo.

- `heap.py` — array-backed binary min-heap plus heap sort.
- `trie.py` — prefix tree with autocomplete (`python trie.py car`).
- `bloom_filter.py` — Bloom filter sized from n and target false-positive rate.
- `union_find.py` — disjoint-set with path compression and union by rank.
- `lru_cache.py` — LRU cache via hash map + doubly linked list.
- `skip_list.py` — probabilistic sorted set with O(log n) add/remove/lookup.
- `ring_buffer.py` — fixed-capacity circular buffer that overwrites the oldest item.
- `segment_tree.py` — iterative segment tree for range sums with point updates.
- `fenwick_tree.py` — binary indexed tree for prefix/range sums with point updates.
- `linked_deque.py` — doubly linked deque with O(1) operations at both ends.
- `avl_tree.py` — self-balancing AVL BST (rotations), stays O(log n) on sorted input.
- `min_stack.py` — stack that reports its minimum in O(1).
- `monotonic_queue.py` — sliding-window maximum via a monotonic deque.
- `sparse_table.py` — O(1) range-minimum queries after an O(n log n) build.
- `treap.py` — randomized BST using split/merge with heap priorities.
- `lfu_cache.py` — O(1) least-frequently-used cache with frequency buckets.
- `interval_merge.py` — set of disjoint ranges with merging add and coverage queries.
- `splay_tree.py` — top-down splay tree; recently accessed keys rise to the root.
- `count_min_sketch.py` — approximate frequency counts in fixed memory (never underestimates).
- `order_statistic_tree.py` — k-th smallest and rank queries via binary descent on a Fenwick tree.
- `xor_trie.py` — binary trie for maximum-XOR-pair and best-XOR-partner queries.
- `rope.py` — rope with O(log n) index, split, insert and delete over big strings.
- `cuckoo_hash.py` — cuckoo hash set with two tables and automatic rehash on eviction cycles.
- `van_emde_boas.py` — van Emde Boas tree with O(log log U) insert, membership and successor.
- `pairing_heap.py` — pairing heap with O(1) push/merge, checked against sorting.
- `disjoint_interval_set.py` — integer set kept as merged intervals with range add/remove.
- `sorted_multiset.py` — bisect-backed sorted multiset with count, rank and kth.
- `bounded_priority_queue.py` — top-k tracker using a size-k heap, checked against sorting.
- `circular_linked_list.py` — circular list with rotate and Josephus elimination.
