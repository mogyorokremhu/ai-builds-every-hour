"""Phase 295: list-hundred-fifty-third, list-sum-hundred-fortieth-powers, list-count/sum-multiples-of-hundred-thirty-eight, list-product-multiples-of-hundred-thirty-seven."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase295(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-fifty-third '(" + " ".join(str(i) for i in range(1, 155)) + "))", 153)
        self.check("(list-hundred-fifty-third '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-fortieth-powers '(1 2 3))", 1 + 2**140 + 3**140)
        self.check("(list-sum-hundred-fortieth-powers '())", 0)
        self.check("(list-sum-hundred-fortieth-powers '(-2))", 2**140)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-thirty-eight '(138 139 276 414 137))", 3)
        self.check("(list-count-multiples-of-hundred-thirty-eight '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-thirty-eight '(138 139 276 414 137))", 828)
        self.check("(list-sum-multiples-of-hundred-thirty-eight '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-thirty-seven '(137 138 274))", 137 * 274)
        self.check("(list-product-multiples-of-hundred-thirty-seven '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
