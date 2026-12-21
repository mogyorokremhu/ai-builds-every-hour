# sorting

Classic sorting algorithms, each self-contained with a self-checking demo.

- `merge_sort.py` — top-down merge sort that counts comparisons.
- `quick_sort.py` — in-place quicksort with median-of-three pivot and swap counter.
- `heap_sort.py` — heap sort using a sift-down max-heap.
- `counting_sort.py` — stable counting sort for integer ranges (handles negatives).
- `radix_sort.py` — LSD radix sort with configurable base.
- `shell_sort.py` — Shell sort using Ciura's gap sequence.
- `insertion_sort.py` — binary insertion sort using `bisect`.
- `cocktail_sort.py` — bidirectional bubble sort with early exit.
- `bucket_sort.py` — bucket sort for floats in [0, 1).
- `gnome_sort.py` — gnome sort (walk forward, step back on inversion).
- `comb_sort.py` — comb sort with a shrinking gap of 1.3.
- `pancake_sort.py` — sorts using only prefix flips and returns the flip list.
- `bitonic_sort.py` — bitonic sorting network (padded to a power of two).
- `strand_sort.py` — pulls ascending strands from the input and merges them.
- `odd_even_sort.py` — odd-even transposition sort that reports rounds used.
- `cycle_sort.py` — cycle sort that minimises writes and reports the write count.
- `tree_sort.py` — binary-search-tree sort with duplicate counters and iterative in-order walk.
- `stooge_sort.py` — deliberately slow recursive stooge sort that counts calls.
- `selection_sort.py` — selection sort plus a double-ended variant, with swap counts.
- `weak_heap_sort.py` — weak-heap sort (reverse bits) that reports its comparison count.
- `sort_race.py` — times several of the sorts on the same input and prints a ranked table.
