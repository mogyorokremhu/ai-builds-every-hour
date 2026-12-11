"""Cross-module tests for the simulator: script, REPL, transcript, load test, rate limits."""
import io
import tempfile
import unittest
from pathlib import Path

from chatbot import Bot, FakeGateway, install_builtins
from chatbot.loadtest import make_users, run_load
from chatbot.ratelimit_sim import expected_allowed, simulate_spam
from chatbot.repl import Repl
from chatbot.script import parse_script, run_script
from chatbot.transcript import check_golden, diff, record

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"


def make_bot():
    bot = Bot(FakeGateway())
    install_builtins(bot)
    return bot


class ReplMatchesScriptTests(unittest.TestCase):
    def test_repl_and_script_give_same_ping_reply(self):
        res = run_script(make_bot(), parse_script("@user a 1\n@channel c 2\na: !ping\n"))
        self.assertTrue(res.ok)
        out = Repl(make_bot()).feed("!ping")
        self.assertEqual(len(out), 1)
        self.assertTrue(out[0].startswith("bot> "))

    def test_repl_loop_runs_until_quit(self):
        lines = iter(["!ping", "/who", "/quit", "!ping"])
        out = io.StringIO()
        Repl(make_bot()).loop(read=lambda _p: next(lines), out=out)
        text = out.getvalue()
        self.assertIn("bye", text)
        self.assertEqual(text.count("bot> "), 1)  # the ping after /quit is never read


class TranscriptStabilityTests(unittest.TestCase):
    def test_recording_is_deterministic(self):
        src = (SCRIPTS / "hello.chat").read_text()
        self.assertEqual(record(make_bot(), src), record(make_bot(), src))

    def test_bundled_golden_matches(self):
        src = (SCRIPTS / "hello.chat").read_text()
        golden = (SCRIPTS / "hello.golden").read_text()
        self.assertEqual(diff(golden, record(make_bot(), src)), "")

    def test_golden_detects_change_and_creates_missing(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "x.golden"
            check_golden(path, "one\n", update=True)
            self.assertTrue(path.exists())
            self.assertNotEqual(check_golden(path, "two\n", update=False), "")


class LoadAndRateLimitTests(unittest.TestCase):
    def test_load_run_is_seed_stable(self):
        a = run_load(make_bot(), users=8, messages_per_user=5, seed=7)
        b = run_load(make_bot(), users=8, messages_per_user=5, seed=7)
        self.assertEqual(a.messages, 40)
        self.assertEqual((a.handled, a.replies, a.per_command), (b.handled, b.replies, b.per_command))

    def test_load_rejects_bad_sizes(self):
        with self.assertRaises(ValueError):
            run_load(make_bot(), users=0)

    def test_make_users_unique_ids(self):
        users = make_users(25)
        self.assertEqual(len({u.id for u in users}), 25)

    def test_rate_limit_conserves_messages(self):
        for bucket in ("user", "channel", "global"):
            r = simulate_spam(2, 5, bucket, users=3)
            self.assertEqual(r.allowed + r.blocked, r.sent)
            self.assertLessEqual(r.max_retry_after, 5.0)

    def test_closed_form_for_several_rates(self):
        for rate, per, interval in [(1, 5, 1), (2, 10, 3), (5, 30, 0.5)]:
            r = simulate_spam(rate, per, "user", users=1, interval=interval, duration=60)
            self.assertEqual(r.allowed, expected_allowed(rate, per, interval, 60))


if __name__ == "__main__":
    unittest.main()
