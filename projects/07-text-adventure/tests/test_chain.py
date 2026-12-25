import unittest

from advent import chain
from advent.verbs import registry
import advent.verbs_take, advent.verbs_go  # noqa: F401
from tests.test_verbs import make_ctx


class SplitTests(unittest.TestCase):
    def test_single(self):
        self.assertEqual(chain.split_chain("take lamp"), ["take lamp"])

    def test_then(self):
        self.assertEqual(chain.split_chain("take lamp then go north"), ["take lamp", "go north"])

    def test_comma_then_and_semicolon(self):
        self.assertEqual(chain.split_chain("take key, then east; look"), ["take key", "east", "look"])

    def test_and_then(self):
        self.assertEqual(chain.split_chain("take key and then drop key"), ["take key", "drop key"])

    def test_sentence_dots(self):
        self.assertEqual(chain.split_chain("take key. east."), ["take key", "east"])

    def test_empty_pieces_ignored(self):
        self.assertEqual(chain.split_chain("look;;"), ["look"])


class RunTests(unittest.TestCase):
    def test_runs_in_order(self):
        seen = []
        out = chain.run_chain(["a", "b"], lambda p: seen.append(p) or "ok")
        self.assertEqual(seen, ["a", "b"])
        self.assertIn("> a\nok", out)

    def test_stops_on_failure(self):
        seen = []
        out = chain.run_chain(["a", "b", "c"], lambda p: seen.append(p) or "You can't do that.")
        self.assertEqual(seen, ["a"])
        self.assertIn("2 later commands not run", out)

    def test_too_many(self):
        out = chain.run_chain(["x"] * 9, lambda p: "ok")
        self.assertIn("too many", out)


class IntegrationTests(unittest.TestCase):
    def test_take_then_east(self):
        ctx = make_ctx()
        out = registry.run_line(ctx, "take key then go east")
        self.assertIn("> take key", out)
        self.assertIn("key", ctx.player.inventory)
        self.assertEqual(ctx.player.location, "lib")

    def test_failure_halts_move(self):
        ctx = make_ctx()
        registry.run_line(ctx, "take zzzz then go east")
        self.assertEqual(ctx.player.location, "hall")


if __name__ == "__main__":
    unittest.main()
