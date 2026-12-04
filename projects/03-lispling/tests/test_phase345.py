"""Phase 345: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase345(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-third '(" + " ".join(str(i) for i in range(1, 205)) + "))", 203)
        self.check("(list-two-hundred-third '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-ninetieth-powers '(1 2 -3))", 1 + 2**190 + 3**190)
        self.check("(list-sum-hundred-ninetieth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-eighty-eight '(188 189 376 564 187))", 3)
        self.check("(list-count-multiples-of-hundred-eighty-eight '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-eighty-eight '(188 189 376 564 187))", 1128)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-eighty-seven '(187 188 374))", 187 * 374)
        self.check("(list-product-multiples-of-hundred-eighty-seven '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
