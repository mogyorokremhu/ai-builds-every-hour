import unittest

from chatbot import (Bot, Channel, CommandOnCooldown, CommandRegistry, CooldownManager,
                     CooldownSpec, FakeGateway, Group, Message, User, cooldown)

A = User(1, "alice")
B = User(2, "bob")
CH = Channel(10, "general", guild_id=5)
CH2 = Channel(11, "other", guild_id=5)


def msg(user=A, ch=CH, t=0.0):
    return Message(1, user, ch, "x", timestamp=t)


class ManagerTests(unittest.TestCase):
    def test_spec_validation(self):
        for args in [(0, 1), (1, 0), (1, 1, "nope")]:
            with self.assertRaises(ValueError):
                CooldownSpec(*args)

    def test_sliding_window(self):
        m, spec = CooldownManager(), CooldownSpec(2, 10)
        m.acquire("c", spec, msg(t=0))
        m.acquire("c", spec, msg(t=1))
        with self.assertRaises(CommandOnCooldown) as cm:
            m.acquire("c", spec, msg(t=2))
        self.assertAlmostEqual(cm.exception.retry_after, 8.0)
        m.acquire("c", spec, msg(t=10.5))  # the t=0 use has expired

    def test_buckets(self):
        m = CooldownManager()
        m.acquire("c", CooldownSpec(1, 5, "user"), msg(A))
        m.acquire("c", CooldownSpec(1, 5, "user"), msg(B))  # other user is fine
        m.acquire("d", CooldownSpec(1, 5, "channel"), msg(A, CH))
        m.acquire("d", CooldownSpec(1, 5, "channel"), msg(A, CH2))
        with self.assertRaises(CommandOnCooldown):
            m.acquire("d", CooldownSpec(1, 5, "channel"), msg(B, CH))
        m.acquire("g", CooldownSpec(1, 5, "global"), msg(A))
        with self.assertRaises(CommandOnCooldown):
            m.acquire("g", CooldownSpec(1, 5, "global"), msg(B, CH2))

    def test_reset_and_error_text(self):
        m, spec = CooldownManager(), CooldownSpec(1, 5)
        m.acquire("c", spec, msg())
        m.reset("c")
        m.acquire("c", spec, msg())
        with self.assertRaises(CommandOnCooldown) as cm:
            m.acquire("c", spec, msg())
        self.assertIn("cooldown", cm.exception.render())


def make():
    gw = FakeGateway()
    reg = CommandRegistry()

    @reg.command("roll")
    @cooldown(1, 30)
    def roll(ctx):
        return "🎲"

    @reg.command("free")
    def free(ctx):
        return "free"

    mod = Group(reg, "mod", aliases=("m",), description="Moderation tools.")

    @mod.command("ban", aliases=("b",))
    def ban(ctx, who: str, days: int = 1):
        """Ban someone."""
        return f"banned {who} {days}d"

    @mod.command("count")
    def count(ctx, *nums: int):
        return str(sum(nums))

    return Bot(gw, reg), gw


class BotTests(unittest.TestCase):
    def test_decorator_cooldown_blocks_then_expires(self):
        bot, gw = make()
        gw.script_message(A, CH, "!roll")
        gw.script_message(A, CH, "!roll", delay=5)
        gw.script_message(B, CH, "!roll", delay=1)
        gw.script_message(A, CH, "!roll", delay=30)
        bot.run()
        t = gw.sent_texts()
        self.assertEqual(t[0], "🎲")
        self.assertIn("cooldown", t[1])
        self.assertIn("25.0s", t[1])
        self.assertEqual(t[2], "🎲")
        self.assertEqual(t[3], "🎲")

    def test_override_and_disable(self):
        bot, gw = make()
        bot.cooldowns.set("roll", None)
        bot.cooldowns.set("free", CooldownSpec(1, 100))
        for _ in range(2):
            gw.script_message(A, CH, "!roll")
            gw.script_message(A, CH, "!free")
        bot.run()
        self.assertEqual(gw.sent_texts().count("🎲"), 2)
        self.assertEqual(gw.sent_texts().count("free"), 1)

    def test_failed_bind_does_not_consume(self):
        bot, gw = make()
        gw.script_message(A, CH, "!roll too many")
        gw.script_message(A, CH, "!roll")
        bot.run()
        self.assertIn("!roll", gw.sent_texts()[0])
        self.assertEqual(gw.sent_texts()[-1], "🎲")

    def test_group_dispatch_alias_and_conversion(self):
        bot, gw = make()
        gw.script_message(A, CH, "!mod ban eve 3")
        gw.script_message(A, CH, "!m b zed")
        gw.script_message(A, CH, "!mod count 1 2 3")
        bot.run()
        self.assertEqual(gw.sent_texts(), ["banned eve 3d", "banned zed 1d", "6"])

    def test_group_errors_and_listing(self):
        bot, gw = make()
        gw.script_message(A, CH, "!mod")
        gw.script_message(A, CH, "!mod bna")
        gw.script_message(A, CH, "!mod ban eve x")
        gw.script_message(A, CH, "!mod ban")
        bot.run()
        t = gw.sent_texts()
        self.assertIn("`ban`", t[0])
        self.assertIn("Did you mean `ban`?", t[1])
        self.assertIn("!mod ban", t[2])
        self.assertIn("!mod ban <who>", t[3])


if __name__ == "__main__":
    unittest.main()
