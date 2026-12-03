"""Phase 321: list-hundred-seventy-ninth, list-sum-hundred-sixty-sixth-powers, list-count/sum-multiples-of-hundred-sixty-four, list-product-multiples-of-hundred-sixty-three."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase321(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-seventy-ninth '(" + " ".join(str(i) for i in range(1, 181)) + "))", 179)
        self.check("(list-hundred-seventy-ninth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-sixty-sixth-powers '(1 2 -3))", 1 + 2**166 + 3**166)
        self.check("(list-sum-hundred-sixty-sixth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-sixty-four '(164 165 328 492 163))", 3)
        self.check("(list-count-multiples-of-hundred-sixty-four '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-sixty-four '(164 165 328 492 163))", 984)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-sixty-three '(163 164 326))", 163 * 326)
        self.check("(list-product-multiples-of-hundred-sixty-three '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
