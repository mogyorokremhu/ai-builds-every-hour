import unittest

from advent import Direction, switches
from advent.doors import Door, attach_door
from advent.switches import Lever, SwitchGate
from advent.verbs import registry
from tests.test_verbs import make_ctx


class SwitchTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()
        self.door = Door("gate", "iron gate", "A gate.", locked=True)
        attach_door(self.ctx.world, "hall", Direction.EAST, self.door)
        for lv in (Lever("red", "red lever", "hall"), Lever("blue", "blue lever", "hall"),
                   Lever("dial", "brass dial", "hall", positions=4)):
            switches.add_lever(self.ctx, lv)

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def gate(self, **kw):
        return switches.add_gate(self.ctx, SwitchGate("g1", "hall", "iron gate", {"red": 1, "blue": 1}, **kw))

    def test_pull_toggles(self):
        self.assertIn("now up", self.run_("pull red lever"))
        self.assertIn("now down", self.run_("flip red lever"))

    def test_unknown_lever(self):
        self.assertIn("no green lever", self.run_("pull green lever"))

    def test_dial_wraps(self):
        for _ in range(3):
            self.run_("pull dial")
        self.assertIn("notch 4 of 4", self.run_("levers"))
        self.assertIn("notch 1 of 4", self.run_("pull dial"))

    def test_set_to_notch(self):
        self.assertIn("notch 3 of 4", self.run_("adjust dial to 3"))
        self.assertIn("only has 4", self.run_("adjust dial to 9"))

    def test_set_up_down(self):
        self.assertIn("now up", self.run_("adjust red lever up"))
        self.assertIn("already up", self.run_("adjust red lever up"))

    def test_gate_opens_when_pattern_matches(self):
        self.gate()
        self.run_("pull red lever")
        self.assertTrue(self.door.locked)
        self.assertIn("unlocks", self.run_("pull blue lever"))
        self.assertFalse(self.door.locked)

    def test_non_latching_gate_relocks(self):
        self.gate()
        self.run_("pull red lever")
        self.run_("pull blue lever")
        self.assertIn("locks again", self.run_("pull red lever"))
        self.assertTrue(self.door.locked)

    def test_latching_gate_stays_open(self):
        self.gate(latching=True)
        self.run_("pull red lever")
        self.run_("pull blue lever")
        self.run_("pull red lever")
        self.assertFalse(self.door.locked)

    def test_linked_levers(self):
        self.ctx.world.levers["red"].links = {"blue": 1}
        self.run_("pull red lever")
        self.assertEqual(self.ctx.world.levers["blue"].state, 1)

    def test_cyclic_links_terminate(self):
        self.ctx.world.levers["red"].links = {"blue": 1}
        self.ctx.world.levers["blue"].links = {"red": 1}
        self.run_("pull red lever")
        self.assertEqual((self.ctx.world.levers["red"].state, self.ctx.world.levers["blue"].state), (1, 1))

    def test_gate_award(self):
        from advent import scoring
        scoring.declare(self.ctx, "g1", 5, "You solved the lever puzzle!")
        self.gate()
        self.run_("pull red lever")
        self.assertIn("lever puzzle", self.run_("pull blue lever"))

    def test_duplicates_and_validation(self):
        with self.assertRaises(ValueError):
            switches.add_lever(self.ctx, Lever("red", "x", "hall"))
        with self.assertRaises(ValueError):
            Lever("x", "x", "hall", positions=1)

    def test_no_levers_message(self):
        self.ctx.player.location = "lib"
        self.assertIn("no levers", self.run_("levers"))


if __name__ == "__main__":
    unittest.main()
