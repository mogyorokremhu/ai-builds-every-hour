"""Phase 303: list-hundred-sixty-first, list-sum-hundred-forty-eighth-powers, list-count/sum-multiples-of-hundred-forty-six, list-product-multiples-of-hundred-forty-five."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase303(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-sixty-first '(" + " ".join(str(i) for i in range(1, 163)) + "))", 161)
        self.check("(list-hundred-sixty-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-forty-eighth-powers '(1 2 3))", 1 + 2**148 + 3**148)
        self.check("(list-sum-hundred-forty-eighth-powers '())", 0)
        self.check("(list-sum-hundred-forty-eighth-powers '(-2))", 2**148)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-forty-six '(146 147 292 438 145))", 3)
        self.check("(list-count-multiples-of-hundred-forty-six '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-forty-six '(146 147 292 438 145))", 876)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-forty-five '(145 146 290))", 145 * 290)
        self.check("(list-product-multiples-of-hundred-forty-five '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
