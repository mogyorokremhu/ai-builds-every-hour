import unittest
from minidb.ast import (ColumnDef, CreateIndex, CreateTable, DropIndex, DropTable, Literal,
                        is_ddl, is_expression, is_statement)


class DdlTests(unittest.TestCase):
    def setUp(self):
        self.t = CreateTable("users", (
            ColumnDef("id", "INTEGER", primary_key=True, not_null=True),
            ColumnDef("name", "TEXT", not_null=True),
            ColumnDef("score", "REAL", default=Literal(0.0)),
        ))

    def test_create_table_helpers(self):
        self.assertEqual(self.t.column_names(), ("id", "name", "score"))
        self.assertEqual(self.t.primary_key(), "id")
        self.assertIsNone(CreateTable("x", (ColumnDef("a"),)).primary_key())

    def test_defaults(self):
        c = ColumnDef("a")
        self.assertEqual(c.type_name, "TEXT")
        self.assertFalse(c.unique or c.not_null or c.primary_key)
        self.assertIsNone(c.default)

    def test_equality_and_hash(self):
        self.assertEqual(DropTable("t", True), DropTable("t", True))
        self.assertNotEqual(DropTable("t"), DropTable("t", True))
        self.assertEqual(hash(DropIndex("i")), hash(DropIndex("i")))

    def test_create_index(self):
        i = CreateIndex("idx", "users", ("name", "score"), unique=True)
        self.assertEqual(i.columns, ("name", "score"))
        self.assertTrue(i.unique)

    def test_classification(self):
        for n in (self.t, DropTable("t"), CreateIndex("i", "t", ("a",)), DropIndex("i")):
            self.assertTrue(is_ddl(n))
            self.assertTrue(is_statement(n))
            self.assertFalse(is_expression(n))
        self.assertFalse(is_ddl(Literal(1)))

    def test_frozen(self):
        with self.assertRaises(Exception):
            self.t.name = "other"  # type: ignore[misc]


if __name__ == "__main__":
    unittest.main()
