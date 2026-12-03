"""Phase 323: list-hundred-eighty-first, list-sum-hundred-sixty-eighth-powers, list-count/sum-multiples-of-hundred-sixty-six, list-product-multiples-of-hundred-sixty-five."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase323(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-eighty-first '(" + " ".join(str(i) for i in range(1, 183)) + "))", 181)
        self.check("(list-hundred-eighty-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-sixty-eighth-powers '(1 2 -3))", 1 + 2**168 + 3**168)
        self.check("(list-sum-hundred-sixty-eighth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-sixty-six '(166 167 332 498 165))", 3)
        self.check("(list-count-multiples-of-hundred-sixty-six '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-sixty-six '(166 167 332 498 165))", 996)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-sixty-five '(165 166 330))", 165 * 330)
        self.check("(list-product-multiples-of-hundred-sixty-five '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
