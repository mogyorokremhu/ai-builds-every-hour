"""Phase 311: list-hundred-sixty-ninth, list-sum-hundred-fifty-sixth-powers, list-count/sum-multiples-of-hundred-fifty-four, list-product-multiples-of-hundred-fifty-three."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase311(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-sixty-ninth '(" + " ".join(str(i) for i in range(1, 171)) + "))", 169)
        self.check("(list-hundred-sixty-ninth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-fifty-sixth-powers '(1 2 -3))", 1 + 2**156 + 3**156)
        self.check("(list-sum-hundred-fifty-sixth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-fifty-four '(154 155 308 462 153))", 3)
        self.check("(list-count-multiples-of-hundred-fifty-four '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-fifty-four '(154 155 308 462 153))", 924)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-fifty-three '(153 154 306))", 153 * 306)
        self.check("(list-product-multiples-of-hundred-fifty-three '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
