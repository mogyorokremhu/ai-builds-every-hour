import unittest

from advent.actors import Actor, actor_location, add_actor
from advent.idle import clear_route, next_index, pause_route, resume_route, set_route, tick_actors
from tests.test_verbs import make_ctx


class IdleTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()
        self.w = self.ctx.world
        add_actor(self.w, Actor("mara", "Mara", "An archivist."), None)

    def test_next_index(self):
        self.assertEqual(next_index(1, 1, 2, "loop"), (0, 1))
        self.assertEqual(next_index(1, 1, 3, "pingpong"), (2, 1))
        self.assertEqual(next_index(2, 1, 3, "pingpong"), (1, -1))
        self.assertEqual(next_index(0, -1, 3, "pingpong"), (1, 1))

    def test_loop_and_messages(self):
        set_route(self.w, "mara", ["hall", "lib"])
        self.assertEqual(actor_location(self.w, "mara"), "hall")
        self.assertEqual(tick_actors(self.w, "hall"), ["Mara leaves."])
        self.assertEqual(tick_actors(self.w, "hall"), ["Mara arrives."])
        self.assertEqual(tick_actors(self.w, "elsewhere"), [])

    def test_every_and_pause(self):
        set_route(self.w, "mara", ["hall", "lib"], every=2)
        self.assertEqual(tick_actors(self.w, "hall"), [])
        self.assertEqual(tick_actors(self.w, "hall"), ["Mara leaves."])
        pause_route(self.w, "mara")
        self.assertEqual(tick_actors(self.w, "lib"), [])
        self.assertEqual(tick_actors(self.w, "lib"), [])
        resume_route(self.w, "mara")
        tick_actors(self.w, "lib")
        self.assertEqual(tick_actors(self.w, "lib"), ["Mara leaves."])

    def test_clear_and_errors(self):
        set_route(self.w, "mara", ["hall", "lib"])
        clear_route(self.w, "mara")
        self.assertEqual(tick_actors(self.w, "hall"), [])
        with self.assertRaises(ValueError):
            set_route(self.w, "mara", ["hall"])
        with self.assertRaises(ValueError):
            set_route(self.w, "mara", ["hall", "lib"], mode="zig")
        with self.assertRaises(KeyError):
            set_route(self.w, "mara", ["hall", "nope"])

    def test_game_hook(self):
        from advent.game import Game
        set_route(self.w, "mara", ["hall", "lib"])
        g = Game(self.w, self.ctx.player)
        self.assertIn("Mara leaves.", g.submit("look"))


if __name__ == "__main__":
    unittest.main()
