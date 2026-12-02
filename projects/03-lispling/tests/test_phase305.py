"""Phase 305: list-hundred-sixty-third, list-sum-hundred-fiftieth-powers, list-count/sum-multiples-of-hundred-forty-eight, list-product-multiples-of-hundred-forty-seven."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase305(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-sixty-third '(" + " ".join(str(i) for i in range(1, 165)) + "))", 163)
        self.check("(list-hundred-sixty-third '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-fiftieth-powers '(1 2 -3))", 1 + 2**150 + 3**150)
        self.check("(list-sum-hundred-fiftieth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-forty-eight '(148 149 296 444 147))", 3)
        self.check("(list-count-multiples-of-hundred-forty-eight '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-forty-eight '(148 149 296 444 147))", 888)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-forty-seven '(147 148 294))", 147 * 294)
        self.check("(list-product-multiples-of-hundred-forty-seven '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
