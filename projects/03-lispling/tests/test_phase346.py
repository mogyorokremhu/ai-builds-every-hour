"""Phase 346: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase346(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-fourth '(" + " ".join(str(i) for i in range(1, 206)) + "))", 204)
        self.check("(list-two-hundred-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-ninety-first-powers '(1 2 -3))", 1 + 2**191 - 3**191)
        self.check("(list-sum-hundred-ninety-first-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-eighty-nine '(189 190 378 567 188))", 3)
        self.check("(list-count-multiples-of-hundred-eighty-nine '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-eighty-nine '(189 190 378 567 188))", 1134)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-eighty-eight '(188 189 376))", 188 * 376)
        self.check("(list-product-multiples-of-hundred-eighty-eight '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
