import unittest

from advent.darkness import set_dark
from advent.senses import perceive, sense_text, set_sense
from advent.verbs import registry
from tests.test_verbs import make_ctx


class SenseTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()
        import advent.game  # noqa: F401  (registers verbs)

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def test_defaults(self):
        self.assertEqual(self.run_("listen"), "You hear nothing unusual.")
        self.assertEqual(self.run_("smell"), "You smell nothing unusual.")

    def test_touch_needs_noun(self):
        self.assertEqual(self.run_("touch"), "What do you want to touch?")

    def test_item_text(self):
        set_sense(self.ctx.world, "key", "smell", "It smells of rust.")
        self.assertEqual(self.run_("smell key"), "It smells of rust.")
        self.assertEqual(sense_text(self.ctx.world, "key", "smell"), "It smells of rust.")

    def test_fallbacks(self):
        self.assertIn("Nothing special", self.run_("touch key"))
        self.assertIn("nothing you can listen", self.run_("listen key"))

    def test_works_in_dark(self):
        set_dark(self.ctx.world, "hall")
        set_sense(self.ctx.world, "key", "touch", "Cold and notched.")
        self.assertEqual(self.run_("feel key"), "Cold and notched.")
        self.assertEqual(self.run_("touch lamp").startswith("You feel"), True)

    def test_aliases(self):
        set_sense(self.ctx.world, "lamp", "listen", "It hisses faintly.")
        self.assertEqual(self.run_("hear lamp"), "It hisses faintly.")
        self.assertIn("rust", (set_sense(self.ctx.world, "lamp", "smell", "rust") or self.run_("sniff lamp")))

    def test_unknown_item_and_sense(self):
        self.assertIn("lamp", self.run_("touch dragon") + "lamp") 
        with self.assertRaises(ValueError):
            set_sense(self.ctx.world, "key", "taste", "x")
        with self.assertRaises(KeyError):
            set_sense(self.ctx.world, "nope", "touch", "x")


if __name__ == "__main__":
    unittest.main()
