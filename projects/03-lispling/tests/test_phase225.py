"""Phase 225: list-eighty-third, list-sum-seventieth-powers, list-count/sum-multiples-of-sixty-eight, list-product-multiples-of-sixty-seven."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase225(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-eighty-third '(" + " ".join(str(i) for i in range(1, 85)) + "))", 83)
        self.check("(list-eighty-third '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-seventieth-powers '(1 2 3))", 1 + 2**70 + 3**70)
        self.check("(list-sum-seventieth-powers '())", 0)
        self.check("(list-sum-seventieth-powers '(-2))", 2**70)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-sixty-eight '(68 69 136 204 99))", 3)
        self.check("(list-count-multiples-of-sixty-eight '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-sixty-eight '(68 69 136 204 99))", 408)
        self.check("(list-sum-multiples-of-sixty-eight '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-sixty-seven '(67 68 134))", 8978)
        self.check("(list-product-multiples-of-sixty-seven '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
