import unittest
from pathlib import Path

from advent.advparser import build_world, load_text, parse_exit, parse_world
from advent.actors import actors_in
from advent.model import Direction

SAMPLE = Path(__file__).resolve().parent.parent / "worlds" / "cellar.adv"


class ParserTests(unittest.TestCase):
    def setUp(self):
        self.spec = parse_world(SAMPLE.read_text(encoding="utf-8"))

    def test_sample_has_no_issues(self):
        self.assertEqual(self.spec.issues, [])
        self.assertEqual([r.id for r in self.spec.rooms], ["cellar", "hall", "tunnel", "garden"])
        self.assertEqual(len(self.spec.items), 3)
        self.assertEqual(len(self.spec.actors), 1)

    def test_types_are_converted(self):
        lamp = self.spec.items[0]
        self.assertEqual(lamp.props["aliases"], ("lantern", "light"))
        self.assertEqual(lamp.props["weight"], 2)
        self.assertIs(self.spec.items[2].props["locked"], True)

    def test_block_text_joined(self):
        d = self.spec.rooms[0].props["description"]
        self.assertTrue(d.startswith("Water drips"))
        self.assertIn("\n\nA rusty grate", d)

    def test_exit_options(self):
        e = parse_exit("garden | door=oak_door", Direction.NORTH, 1)
        self.assertEqual((e.target, e.text, e.options), ("garden", "", {"door": "oak_door"}))
        e = parse_exit("tunnel | A low tunnel.", Direction.EAST, 1)
        self.assertEqual(e.text, "A low tunnel.")

    def test_build_sample(self):
        b = load_text(SAMPLE.read_text(encoding="utf-8"))
        self.assertEqual((b.title, b.start), ("The Cellar Key", "cellar"))
        self.assertEqual(len(b.world.rooms), 4)
        self.assertEqual(b.world.item_location["lamp"], "cellar")
        self.assertEqual(b.world.room("hall").exit_toward(Direction.NORTH).door, "oak_door")
        self.assertEqual([a.id for a in actors_in(b.world, "hall")], ["ghost"])

    def test_issues_have_lines(self):
        s = parse_world("name: x\n@room a\nname: A\nname: B\nbogus: 1\nexit.sideways: a\n"
                        "@room a\n@item i\nweight: lots\n")
        got = {(i.line, i.message) for i in s.issues}
        self.assertIn((1, "property outside a section"), got)
        self.assertIn((4, "duplicate property 'name'"), got)
        self.assertIn((5, "unknown property 'bogus' in @room"), got)
        self.assertIn((6, "bad exit direction 'sideways'"), got)
        self.assertIn((7, "duplicate id 'a'"), got)
        self.assertIn((9, "bad value for 'weight': 'lots'"), got)

    def test_build_reports_missing(self):
        with self.assertRaises(ValueError) as cm:
            load_text("@room a\nexit.north: nowhere\n")
        self.assertIn("no name", str(cm.exception))

    def test_unknown_exit_target_and_pending_location(self):
        text = ("@room a\nname: A\nexit.north: b\n@item box\nname: box\nlocation: a\n"
                "@item coin\nname: coin\nlocation: box\n")
        with self.assertRaises(ValueError) as cm:
            load_text(text)
        self.assertIn("unknown room 'b'", str(cm.exception))
        b = build_world(parse_world(text.replace("exit.north: b\n", "")))
        self.assertEqual(b.pending_locations, {"coin": "box"})


if __name__ == "__main__":
    unittest.main()
