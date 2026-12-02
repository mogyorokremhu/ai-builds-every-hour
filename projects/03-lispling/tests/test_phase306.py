"""Phase 306: list-hundred-sixty-fourth, list-sum-hundred-fifty-first-powers, list-count/sum-multiples-of-hundred-forty-nine, list-product-multiples-of-hundred-forty-eight."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase306(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-sixty-fourth '(" + " ".join(str(i) for i in range(1, 166)) + "))", 164)
        self.check("(list-hundred-sixty-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-fifty-first-powers '(1 2 -3))", 1 + 2**151 - 3**151)
        self.check("(list-sum-hundred-fifty-first-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-forty-nine '(149 150 298 447 148))", 3)
        self.check("(list-count-multiples-of-hundred-forty-nine '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-forty-nine '(149 150 298 447 148))", 894)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-forty-eight '(148 149 296))", 148 * 296)
        self.check("(list-product-multiples-of-hundred-forty-eight '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
