import unittest
from minidb import ast as A
from minidb.visitor import (Transformer, Visitor, children, contains_aggregate, depth,
                            find_all, referenced_columns, transform, walk)

EXPR = A.BinaryOp("AND",
                  A.BinaryOp(">", A.Column("age", "u"), A.Literal(18)),
                  A.InList(A.Column("city"), (A.Literal("a"), A.Literal("b"))))
SEL = A.Select(items=(A.SelectItem(A.FunctionCall("count", (A.Star(),))), A.SelectItem(A.Column("age", "u"))),
               table=A.TableRef("users", "u"), where=EXPR,
               order_by=(A.OrderItem(A.Column("city")),))


class VisitorTests(unittest.TestCase):
    def test_children_flatten(self):
        self.assertEqual(len(list(children(EXPR.right))), 3)
        self.assertEqual(list(children(A.Literal(1))), [])

    def test_walk_preorder(self):
        nodes = list(walk(EXPR))
        self.assertIs(nodes[0], EXPR)
        self.assertEqual(len(nodes), 8)

    def test_find_and_columns(self):
        self.assertEqual(len(find_all(SEL, A.Literal)), 3)
        self.assertEqual(referenced_columns(SEL), ["u.age", "city"])

    def test_aggregate_depth(self):
        self.assertTrue(contains_aggregate(SEL))
        self.assertFalse(contains_aggregate(EXPR))
        self.assertEqual(depth(A.Literal(1)), 1)
        self.assertEqual(depth(EXPR), 3)

    def test_visitor_dispatch(self):
        class Counter(Visitor):
            def __init__(self): self.cols = 0
            def visit_Column(self, n): self.cols += 1
        c = Counter(); c.visit(SEL)
        self.assertEqual(c.cols, 4)

    def test_transformer_replaces(self):
        class Up(Transformer):
            def visit_Literal(self, n):
                return A.Literal(n.value + 1) if isinstance(n.value, int) else n
        out = Up().visit(EXPR)
        self.assertEqual(out.left.right.value, 19)
        self.assertEqual(EXPR.left.right.value, 18)

    def test_transformer_identity_shares(self):
        self.assertIs(Transformer().visit(SEL), SEL)

    def test_transform_fn(self):
        out = transform(SEL, lambda n: A.Column(n.name.upper(), n.table) if isinstance(n, A.Column) else None)
        self.assertEqual(referenced_columns(out), ["u.AGE", "CITY"])


if __name__ == "__main__":
    unittest.main()
