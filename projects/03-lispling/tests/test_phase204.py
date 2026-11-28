"""Phase 204: list-sixty-second, list-sum-forty-ninth-powers, list-count/sum-multiples-of-forty-seven, list-product-multiples-of-forty-six."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase204(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-sixty-second '(" + " ".join(str(i) for i in range(1, 64)) + "))", 62)
        self.check("(list-sixty-second '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-forty-ninth-powers '(1 2 3))", 1 + 2**49 + 3**49)
        self.check("(list-sum-forty-ninth-powers '())", 0)
        self.check("(list-sum-forty-ninth-powers '(-2))", -(2**49))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-forty-seven '(47 48 94 141 100))", 3)
        self.check("(list-count-multiples-of-forty-seven '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-forty-seven '(47 48 94 141 100))", 282)
        self.check("(list-sum-multiples-of-forty-seven '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-forty-six '(46 47 92))", 4232)
        self.check("(list-product-multiples-of-forty-six '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
