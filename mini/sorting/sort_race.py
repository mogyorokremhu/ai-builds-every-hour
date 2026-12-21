"""Race the sorts in this folder on the same input and print a comparison table."""
import random
import time

import comb_sort, heap_sort, insertion_sort, merge_sort, quick_sort, shell_sort


def _find(mod):
    for name in dir(mod):
        if name.endswith("_sort") and callable(getattr(mod, name)):
            return getattr(mod, name)
    raise LookupError(mod.__name__)


def race(n: int = 2000, seed: int = 1) -> list[tuple[str, float, bool]]:
    rng = random.Random(seed)
    data = [rng.randrange(10 * n) for _ in range(n)]
    want = sorted(data)
    rows = []
    for mod in (insertion_sort, shell_sort, comb_sort, heap_sort, merge_sort, quick_sort):
        fn = _find(mod)
        t = time.perf_counter()
        try:
            out = fn(list(data))
            if isinstance(out, tuple):
                out = out[0]
            ok = out == want if out is not None else False
        except Exception:
            ok = False
        rows.append((mod.__name__, time.perf_counter() - t, ok))
    return sorted(rows, key=lambda r: r[1])


if __name__ == "__main__":
    for name, secs, ok in race():
        print(f"{name:16s} {secs * 1000:8.2f} ms  {'ok' if ok else 'unverified'}")
