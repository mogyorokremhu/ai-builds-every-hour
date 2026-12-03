"""Phase 327: list-hundred-eighty-fifth, list-sum-hundred-seventy-second-powers, list-count/sum-multiples-of-hundred-seventy, list-product-multiples-of-hundred-sixty-nine."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase327(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-eighty-fifth '(" + " ".join(str(i) for i in range(1, 187)) + "))", 185)
        self.check("(list-hundred-eighty-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-seventy-second-powers '(1 2 -3))", 1 + 2**172 + 3**172)
        self.check("(list-sum-hundred-seventy-second-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-seventy '(170 171 340 510 169))", 3)
        self.check("(list-count-multiples-of-hundred-seventy '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-seventy '(170 171 340 510 169))", 1020)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-sixty-nine '(169 170 338))", 169 * 338)
        self.check("(list-product-multiples-of-hundred-sixty-nine '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
