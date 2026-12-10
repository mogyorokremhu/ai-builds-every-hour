import unittest

from chatbot import (Bot, Channel, FakeGateway, Guild, Message, Permission as P, User,
                     CheckFailure, guild_only, has_permission, has_role, is_owner)
from chatbot.checks import run_checks

OWNER, ALICE, BOB = User(100, "owner"), User(1, "alice"), User(2, "bob")
CH = Channel(10, "general", guild_id=5)
DM = Channel(11, "dm")


class ChecksTests(unittest.TestCase):
    def setUp(self):
        self.bot = Bot(FakeGateway())
        self.bot.gateway.connect()
        g = Guild(5, "g", OWNER.id)
        for u in (OWNER, ALICE, BOB):
            g.add_member(u)
        self.bot.add_guild(g)
        self.bot.permissions.create_role(5, "mod", P.KICK_MEMBERS)
        self.bot.permissions.assign(5, ALICE.id, "mod")
        reg = self.bot.registry

        @reg.command("kick")
        @has_permission(P.KICK_MEMBERS)
        def kick(ctx, who: str): return f"kicked {who}"

        @reg.command("modonly")
        @has_role("mod", "admin")
        def modonly(ctx): return "hi mod"

        @reg.command("secret")
        @is_owner()
        def secret(ctx): return "42"

        @reg.command("here")
        @guild_only()
        def here(ctx): return "in guild"

    def run_cmd(self, user, text, ch=CH):
        gw = self.bot.gateway
        n = len(gw.sent)
        self.bot.handle_message(Message(n + 1, user, ch, text))
        return [m.content for m in gw.sent[n:]]

    def test_permission_check(self):
        self.assertEqual(self.run_cmd(ALICE, "!kick x"), ["kicked x"])
        out = self.run_cmd(BOB, "!kick x")[0]
        self.assertIn("KICK_MEMBERS", out)

    def test_role_check(self):
        self.assertEqual(self.run_cmd(ALICE, "!modonly"), ["hi mod"])
        self.assertIn("`mod` or `admin`", self.run_cmd(BOB, "!modonly")[0])
        self.assertEqual(self.run_cmd(OWNER, "!modonly"), ["hi mod"])

    def test_owner_check_and_bot_owner_ids(self):
        self.assertEqual(self.run_cmd(OWNER, "!secret"), ["42"])
        self.assertIn("owner", self.run_cmd(ALICE, "!secret")[0])
        self.bot.owner_ids.add(ALICE.id)
        self.assertEqual(self.run_cmd(ALICE, "!secret"), ["42"])

    def test_guild_only_in_dm(self):
        self.assertEqual(self.run_cmd(BOB, "!here"), ["in guild"])
        self.assertIn("only works in a server", self.run_cmd(BOB, "!here", DM)[0])

    def test_failed_check_does_not_use_cooldown_or_count(self):
        before = self.bot.commands_run
        self.run_cmd(BOB, "!kick x")
        self.assertEqual(self.bot.commands_run, before)

    def test_failure_carries_command_and_check(self):
        events = []
        self.bot.events.on("command_error", lambda ctx, exc: events.append(exc))
        self.run_cmd(BOB, "!kick x")
        self.assertIsInstance(events[0], CheckFailure)
        self.assertEqual((events[0].command, events[0].check), ("kick", "has_permission"))

    def test_stacked_checks_all_apply(self):
        @has_role("mod")
        @is_owner()
        def f(ctx): ...
        self.assertEqual(len(f.__checks__), 2)


if __name__ == "__main__":
    unittest.main()
