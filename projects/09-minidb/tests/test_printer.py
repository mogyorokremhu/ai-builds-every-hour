import unittest
from minidb import ast as A
from minidb.printer import quote_ident, to_sql


def col(n, t=None):
    return A.Column(n, t)


class PrinterTests(unittest.TestCase):
    def test_quote(self):
        self.assertEqual(quote_ident("abc_1"), "abc_1")
        self.assertEqual(quote_ident("my col"), '"my col"')
        self.assertEqual(quote_ident('a"b'), '"a""b"')

    def test_literals(self):
        self.assertEqual(to_sql(A.Literal("it's")), "'it''s'")
        self.assertEqual(to_sql(A.Literal(None)), "NULL")
        self.assertEqual(to_sql(A.Literal(True)), "TRUE")
        self.assertEqual(to_sql(A.Literal(2.5)), "2.5")

    def test_precedence_parens(self):
        e = A.BinaryOp("*", A.BinaryOp("+", col("a"), col("b")), col("c"))
        self.assertEqual(to_sql(e), "(a + b) * c")
        e = A.BinaryOp("+", col("a"), A.BinaryOp("*", col("b"), col("c")))
        self.assertEqual(to_sql(e), "a + b * c")
        e = A.BinaryOp("-", col("a"), A.BinaryOp("-", col("b"), col("c")))
        self.assertEqual(to_sql(e), "a - (b - c)")
        e = A.BinaryOp("AND", A.BinaryOp("OR", col("a"), col("b")), col("c"))
        self.assertEqual(to_sql(e), "(a OR b) AND c")

    def test_special_exprs(self):
        self.assertEqual(to_sql(A.IsNull(col("x"), True)), "x IS NOT NULL")
        self.assertEqual(to_sql(A.Between(col("x"), A.Literal(1), A.Literal(5))), "x BETWEEN 1 AND 5")
        self.assertEqual(to_sql(A.InList(col("x"), (A.Literal(1), A.Literal(2)), True)), "x NOT IN (1, 2)")
        self.assertEqual(to_sql(A.FunctionCall("count", (A.Star(),))), "COUNT(*)")
        c = A.Case(((A.BinaryOp(">", col("x"), A.Literal(0)), A.Literal("pos")),), A.Literal("neg"))
        self.assertEqual(to_sql(c), "CASE WHEN x > 0 THEN 'pos' ELSE 'neg' END")
        self.assertEqual(to_sql(A.UnaryOp("NOT", A.BinaryOp("=", col("a"), col("b")))), "NOT a = b")

    def test_select(self):
        s = A.Select(items=(A.SelectItem(col("id")), A.SelectItem(col("n"), "name")),
                     table=A.TableRef("users", "u"),
                     where=A.BinaryOp(">", col("id"), A.Literal(3)),
                     order_by=(A.OrderItem(col("id"), True),), limit=5, offset=2, distinct=True)
        self.assertEqual(to_sql(s), "SELECT DISTINCT id, n AS name FROM users AS u WHERE id > 3 "
                                    "ORDER BY id DESC LIMIT 5 OFFSET 2;")

    def test_dml(self):
        self.assertEqual(to_sql(A.Insert("t", ("a", "b"), ((A.Literal(1), A.Literal("x")), (A.Literal(2), A.Literal("y"))))),
                         "INSERT INTO t (a, b) VALUES (1, 'x'), (2, 'y');")
        self.assertEqual(to_sql(A.Update("t", (A.Assignment("a", A.Literal(1)),), A.BinaryOp("=", col("b"), A.Literal(2)))),
                         "UPDATE t SET a = 1 WHERE b = 2;")
        self.assertEqual(to_sql(A.Delete("t")), "DELETE FROM t;")

    def test_ddl(self):
        ct = A.CreateTable("users", (A.ColumnDef("id", "INTEGER", primary_key=True, not_null=True),
                                     A.ColumnDef("score", "REAL", default=A.Literal(0.0))), True)
        self.assertEqual(to_sql(ct), "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY NOT NULL, score REAL DEFAULT 0.0);")
        self.assertEqual(to_sql(A.DropTable("t", True)), "DROP TABLE IF EXISTS t;")
        self.assertEqual(to_sql(A.CreateIndex("i", "t", ("a", "b"), unique=True)), "CREATE UNIQUE INDEX i ON t (a, b);")
        self.assertEqual(to_sql(A.DropIndex("i")), "DROP INDEX i;")


if __name__ == "__main__":
    unittest.main()
