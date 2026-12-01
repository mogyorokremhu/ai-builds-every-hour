"""Phase 284: list-hundred-forty-second, list-sum-hundred-twenty-ninth-powers, list-count/sum-multiples-of-hundred-twenty-seven, list-product-multiples-of-hundred-twenty-six."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase284(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-forty-second '(" + " ".join(str(i) for i in range(1, 145)) + "))", 142)
        self.check("(list-hundred-forty-second '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-twenty-ninth-powers '(1 2 3))", 1 + 2**129 + 3**129)
        self.check("(list-sum-hundred-twenty-ninth-powers '())", 0)
        self.check("(list-sum-hundred-twenty-ninth-powers '(-2))", -(2**129))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-twenty-seven '(127 128 254 381 126))", 3)
        self.check("(list-count-multiples-of-hundred-twenty-seven '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-twenty-seven '(127 128 254 381 126))", 762)
        self.check("(list-sum-multiples-of-hundred-twenty-seven '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-twenty-six '(126 127 252))", 126 * 252)
        self.check("(list-product-multiples-of-hundred-twenty-six '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
