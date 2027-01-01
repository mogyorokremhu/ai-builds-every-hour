import dataclasses
import unittest
from minidb.ast import (Between, BinaryOp, Case, Column, Delete, FunctionCall, InList, Insert,
                        IsNull, Literal, OrderItem, Select, SelectItem, Star, TableRef, UnaryOp,
                        Update, Assignment, is_expression, is_statement)


class ExpressionTests(unittest.TestCase):
    def test_literal_and_column(self):
        self.assertEqual(Literal(3), Literal(3))
        self.assertNotEqual(Literal(3), Literal(4))
        self.assertEqual(Column("id", "t").table, "t")
        self.assertIsNone(Column("id").table)

    def test_nesting_and_equality(self):
        a = BinaryOp("+", Column("a"), BinaryOp("*", Literal(2), Literal(3)))
        b = BinaryOp("+", Column("a"), BinaryOp("*", Literal(2), Literal(3)))
        self.assertEqual(a, b)
        self.assertEqual(hash(a), hash(b))

    def test_function_call_defaults(self):
        f = FunctionCall("COUNT", (Star(),))
        self.assertFalse(f.distinct)
        self.assertEqual(f.args[0], Star())

    def test_frozen(self):
        with self.assertRaises(dataclasses.FrozenInstanceError):
            Literal(1).value = 2  # type: ignore[misc]

    def test_predicates(self):
        self.assertTrue(IsNull(Column("x"), negated=True).negated)
        self.assertEqual(Between(Column("x"), Literal(1), Literal(5)).high, Literal(5))
        self.assertEqual(len(InList(Column("x"), (Literal(1), Literal(2))).items), 2)

    def test_case(self):
        c = Case(((BinaryOp(">", Column("x"), Literal(0)), Literal("pos")),), Literal("neg"))
        self.assertEqual(c.else_, Literal("neg"))
        self.assertEqual(len(c.whens), 1)

    def test_unary(self):
        self.assertEqual(UnaryOp("NOT", Literal(True)).op, "NOT")


class StatementTests(unittest.TestCase):
    def test_select(self):
        s = Select(items=(SelectItem(Star()),), table=TableRef("users", "u"),
                   where=BinaryOp("=", Column("id"), Literal(1)),
                   order_by=(OrderItem(Column("name"), True),), limit=10)
        self.assertEqual(s.table.alias, "u")
        self.assertTrue(s.order_by[0].descending)
        self.assertIsNone(s.offset)

    def test_insert_update_delete(self):
        i = Insert("t", ("a", "b"), ((Literal(1), Literal("x")), (Literal(2), Literal("y"))))
        self.assertEqual(len(i.rows), 2)
        u = Update("t", (Assignment("a", Literal(5)),), None)
        self.assertEqual(u.assignments[0].column, "a")
        self.assertIsNone(Delete("t").where)

    def test_classification(self):
        self.assertTrue(is_expression(Literal(1)))
        self.assertFalse(is_expression(Delete("t")))
        self.assertTrue(is_statement(Delete("t")))
        self.assertFalse(is_statement(Column("a")))


if __name__ == "__main__":
    unittest.main()
