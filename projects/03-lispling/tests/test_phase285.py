"""Phase 285: list-hundred-forty-third, list-sum-hundred-thirtieth-powers, list-count/sum-multiples-of-hundred-twenty-eight, list-product-multiples-of-hundred-twenty-seven."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase285(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-forty-third '(" + " ".join(str(i) for i in range(1, 146)) + "))", 143)
        self.check("(list-hundred-forty-third '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-thirtieth-powers '(1 2 3))", 1 + 2**130 + 3**130)
        self.check("(list-sum-hundred-thirtieth-powers '())", 0)
        self.check("(list-sum-hundred-thirtieth-powers '(-2))", 2**130)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-twenty-eight '(128 129 256 384 127))", 3)
        self.check("(list-count-multiples-of-hundred-twenty-eight '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-twenty-eight '(128 129 256 384 127))", 768)
        self.check("(list-sum-multiples-of-hundred-twenty-eight '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-twenty-seven '(127 128 254))", 127 * 254)
        self.check("(list-product-multiples-of-hundred-twenty-seven '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
