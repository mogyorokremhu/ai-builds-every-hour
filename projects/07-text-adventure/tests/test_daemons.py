import unittest

from advent.clock import advance
from advent.daemons import active_daemons, add_daemon, fire_daemons, stop_daemon
from advent.game import Game
from tests.test_verbs import make_ctx


class DaemonTests(unittest.TestCase):
    def test_repeats_every_n_turns_via_game(self):
        ctx = make_ctx()
        add_daemon(ctx.world, 2, "Drip.", flag="dripped")
        g = Game(ctx.world, ctx.player)
        out = [g.submit("look") for _ in range(4)]
        self.assertEqual([("Drip." in o) for o in out], [False, True, False, True])
        self.assertIn("dripped", ctx.world.flags_set)

    def test_limit_and_callable_text(self):
        w = make_ctx().world
        add_daemon(w, 1, lambda world, n: f"tick {n}", limit=2)
        seen = []
        for _ in range(4):
            advance(w)
            seen += fire_daemons(w, "x")
        self.assertEqual(seen, ["tick 1", "tick 2"])
        self.assertEqual(active_daemons(w), [])

    def test_room_limit_and_stop(self):
        w = make_ctx().world
        add_daemon(w, 1, "Hum.", room="cellar", flag="hum", name="hum")
        advance(w)
        self.assertEqual(fire_daemons(w, "attic"), [])
        self.assertIn("hum", w.flags_set)
        advance(w)
        self.assertEqual(fire_daemons(w, "cellar"), ["Hum."])
        self.assertEqual(stop_daemon(w, "hum"), 1)
        advance(w)
        self.assertEqual(fire_daemons(w, "cellar"), [])

    def test_bad_args(self):
        w = make_ctx().world
        with self.assertRaises(ValueError):
            add_daemon(w, 0, "x")
        with self.assertRaises(ValueError):
            add_daemon(w, 1, "x", limit=0)


if __name__ == "__main__":
    unittest.main()
