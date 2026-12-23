import unittest

from advent.actors import (Actor, actor_location, actors_in, add_actor, find_actor_in, move_actor,
                           presence_line)
from advent.darkness import set_dark
from advent.verbs import registry
from tests.test_verbs import make_ctx


class ActorTests(unittest.TestCase):
    def setUp(self):
        import advent.game  # noqa: F401
        self.ctx = make_ctx()
        self.w = self.ctx.world
        self.mara = add_actor(self.w, Actor("mara", "Mara Vell", "A tall archivist.", ("archivist",)), "hall")

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def test_placement_and_move(self):
        self.assertEqual(actor_location(self.w, "mara"), "hall")
        move_actor(self.w, "mara", "lib")
        self.assertEqual(actors_in(self.w, "hall"), [])
        self.assertEqual(actors_in(self.w, "lib"), [self.mara])
        move_actor(self.w, "mara", None)
        self.assertEqual(actors_in(self.w, "lib"), [])

    def test_validation(self):
        with self.assertRaises(ValueError):
            add_actor(self.w, Actor("mara", "Other", "x"), "hall")
        with self.assertRaises(KeyError):
            add_actor(self.w, Actor("z", "Z", "x"), "nowhere")
        with self.assertRaises(KeyError):
            move_actor(self.w, "ghost", "hall")

    def test_matching(self):
        for w in ("mara", "Vell", "archivist", "Mara Vell"):
            self.assertIs(find_actor_in(self.w, "hall", w), self.mara)
        self.assertIsNone(find_actor_in(self.w, "hall", "tom"))
        self.assertIsNone(find_actor_in(self.w, "hall", None))

    def test_presence_line(self):
        self.assertEqual(presence_line(self.w, "hall"), "Mara Vell is here.")
        add_actor(self.w, Actor("tom", "Tom", "A lad."), "hall")
        self.assertEqual(presence_line(self.w, "hall"), "Mara Vell and Tom are here.")
        self.assertEqual(presence_line(self.w, "lib"), "")

    def test_look_lists_actor(self):
        self.assertIn("Mara Vell is here.", self.run_("look"))

    def test_examine_actor(self):
        self.assertIn("tall archivist", self.run_("examine archivist"))

    def test_people_verb(self):
        self.assertEqual(self.run_("people"), "Mara Vell is here.")
        move_actor(self.w, "mara", "lib")
        self.assertEqual(self.run_("who"), "There is no one else here.")

    def test_examine_actor_in_dark(self):
        set_dark(self.w, "hall")
        self.ctx.player.inventory.clear()
        self.assertNotIn("tall", self.run_("examine archivist"))


if __name__ == "__main__":
    unittest.main()
