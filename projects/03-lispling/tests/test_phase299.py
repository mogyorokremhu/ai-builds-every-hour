"""Phase 299: list-hundred-fifty-seventh, list-sum-hundred-forty-fourth-powers, list-count/sum-multiples-of-hundred-forty-two, list-product-multiples-of-hundred-forty-one."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase299(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-fifty-seventh '(" + " ".join(str(i) for i in range(1, 159)) + "))", 157)
        self.check("(list-hundred-fifty-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-forty-fourth-powers '(1 2 3))", 1 + 2**144 + 3**144)
        self.check("(list-sum-hundred-forty-fourth-powers '())", 0)
        self.check("(list-sum-hundred-forty-fourth-powers '(-2))", 2**144)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-forty-two '(142 143 284 426 141))", 3)
        self.check("(list-count-multiples-of-hundred-forty-two '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-forty-two '(142 143 284 426 141))", 852)
        self.check("(list-sum-multiples-of-hundred-forty-two '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-forty-one '(141 142 282))", 141 * 282)
        self.check("(list-product-multiples-of-hundred-forty-one '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
