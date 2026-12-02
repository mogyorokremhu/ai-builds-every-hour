"""Phase 308: list-hundred-sixty-sixth, list-sum-hundred-fifty-third-powers, list-count/sum-multiples-of-hundred-fifty-one, list-product-multiples-of-hundred-fifty."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase308(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-sixty-sixth '(" + " ".join(str(i) for i in range(1, 168)) + "))", 166)
        self.check("(list-hundred-sixty-sixth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-fifty-third-powers '(1 2 -3))", 1 + 2**153 - 3**153)
        self.check("(list-sum-hundred-fifty-third-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-fifty-one '(151 152 302 453 150))", 3)
        self.check("(list-count-multiples-of-hundred-fifty-one '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-fifty-one '(151 152 302 453 150))", 906)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-fifty '(150 151 300))", 150 * 300)
        self.check("(list-product-multiples-of-hundred-fifty '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
