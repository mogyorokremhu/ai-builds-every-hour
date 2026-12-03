"""Phase 325: list-hundred-eighty-third, list-sum-hundred-seventieth-powers, list-count/sum-multiples-of-hundred-sixty-eight, list-product-multiples-of-hundred-sixty-seven."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase325(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-eighty-third '(" + " ".join(str(i) for i in range(1, 185)) + "))", 183)
        self.check("(list-hundred-eighty-third '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-seventieth-powers '(1 2 -3))", 1 + 2**170 + 3**170)
        self.check("(list-sum-hundred-seventieth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-sixty-eight '(168 169 336 504 167))", 3)
        self.check("(list-count-multiples-of-hundred-sixty-eight '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-sixty-eight '(168 169 336 504 167))", 1008)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-sixty-seven '(167 168 334))", 167 * 334)
        self.check("(list-product-multiples-of-hundred-sixty-seven '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
