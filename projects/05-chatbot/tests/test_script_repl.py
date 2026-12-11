"""Scripted conversations and the interactive REPL."""
import io
import unittest
from pathlib import Path

from chatbot import Bot, FakeGateway, install_builtins
from chatbot.repl import Repl
from chatbot.script import ScriptError, parse_script, run_script

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"


def make_bot():
    bot = Bot(FakeGateway())
    install_builtins(bot)
    return bot


class ScriptTests(unittest.TestCase):
    def test_parse_declarations_and_steps(self):
        s = parse_script("@user a 1\n@channel c 2 9\na: !ping\n= x\n")
        self.assertEqual(s.users["a"].id, 1)
        self.assertEqual(s.channels["c"].guild_id, 9)
        self.assertEqual([st.kind for st in s.steps], ["say", "equals"])

    def test_errors_carry_line_numbers(self):
        for src, frag in [("@user a\n", "line 1"), ("@bogus\n", "unknown"),
                          ("@channel c 1\nz: hi\n", "undeclared user"),
                          ("@user a 1\na: hi\n", "undeclared channel"), ("@user a 1\n???\n", "line 2")]:
            with self.assertRaises(ScriptError) as cm:
                parse_script(src)
            self.assertIn(frag, str(cm.exception))

    def test_bundled_script_passes(self):
        res = run_script(make_bot(), parse_script((SCRIPTS / "hello.chat").read_text()))
        self.assertTrue(res.ok, res.failures)
        self.assertEqual(res.transcript[0], "alice#general: !ping")

    def test_failures_reported(self):
        src = "@user a 1\n@channel c 2\na: !ping\n= nope\n= extra\na: chat\n! s\n"
        res = run_script(make_bot(), parse_script(src))
        self.assertEqual(len(res.failures), 2)
        self.assertIn("expected 'nope'", res.failures[0])
        self.assertIn("no reply left", res.failures[1])

    def test_silent_failure(self):
        res = run_script(make_bot(), parse_script("@user a 1\n@channel c 2\na: !ping\n! quiet\n"))
        self.assertFalse(res.ok)

    def test_wait_advances_gateway_clock(self):
        bot = make_bot()
        run_script(bot, parse_script("@user a 1\n@channel c 2\n@wait 30\na: hi\n@wait 5\na: yo\n"))
        self.assertEqual(bot.gateway.clock, 35)


class ReplTests(unittest.TestCase):
    def test_feed_and_meta(self):
        r = Repl(make_bot())
        self.assertTrue(r.feed("!ping")[0].startswith("bot> "))
        self.assertEqual(r.feed("/as bob"), ["* now speaking as bob"])
        self.assertEqual(r.feed("/in #dev"), ["* now in #dev"])
        self.assertEqual(r.feed("/who"), ["* you, bob"])
        self.assertEqual(r.prompt(), "bob#dev> ")
        self.assertEqual(r.feed(""), [])
        self.assertIn("unknown", r.feed("/zzz")[0])

    def test_loop_reads_until_quit(self):
        r = Repl(make_bot())
        lines = iter(["!ping", "/quit", "!ping"])
        out = io.StringIO()
        r.loop(lambda _p: next(lines), out)
        self.assertEqual(out.getvalue().count("bot>"), 1)
        self.assertIn("bye", out.getvalue())

    def test_loop_stops_on_eof(self):
        def eof(_p):
            raise EOFError
        Repl(make_bot()).loop(eof, io.StringIO())


if __name__ == "__main__":
    unittest.main()
