import unittest

from advent.game import Game
from tests.test_verbs import make_ctx


def make_game(intro="Welcome."):
    c = make_ctx()
    return Game(c.world, c.player, intro)


class GameTests(unittest.TestCase):
    def test_start_buffers_intro_and_room_once(self):
        g = make_game()
        g.start()
        g.start()
        self.assertEqual(g.pending(), 2)
        out = g.flush()
        self.assertTrue(out.startswith("Welcome."))
        self.assertIn("Hall", out)
        self.assertEqual(g.pending(), 0)

    def test_submit_buffers_and_returns(self):
        g = make_game()
        r = g.submit("take key")
        self.assertTrue(g.ctx.player.carrying("key"))
        self.assertEqual(g.flush(), r)
        self.assertEqual(g.turns, 1)

    def test_empty_line(self):
        g = make_game()
        self.assertEqual(g.submit("   "), "I beg your pardon?")
        self.assertEqual(g.turns, 0)

    def test_script_stops_after_quit(self):
        g = make_game()
        out = g.run_script(["take key", "quit", "take lamp"])
        self.assertTrue(g.finished)
        self.assertIn("Goodbye", out)
        self.assertEqual(g.submit("look"), "")

    def test_play_with_injected_io(self):
        g = make_game("Hi.")
        lines = iter(["i", "quit"])
        shown = []
        g.play(lambda p: next(lines), shown.append)
        self.assertEqual(len(shown), 3)
        self.assertIn("Goodbye", shown[-1])

    def test_play_handles_eof(self):
        g = make_game()
        def eof(_):
            raise EOFError
        shown = []
        g.play(eof, shown.append)
        self.assertEqual(len(shown), 1)


if __name__ == "__main__":
    unittest.main()
