import unittest

from advent.scripthooks import ScriptHooks
from advent.scriptrules import parse_script
from advent.verbs import registry, Context
from advent import verbs_take, verbs_go, verbs_look  # noqa: F401
from test_player import make


def ctx_with(src):
    w, p = make()
    ctx = Context(w, p)
    ctx.script = ScriptHooks(ctx, src)
    return ctx, p


class VerbRuleTests(unittest.TestCase):
    def test_parse_verb_and_item(self):
        rules = parse_script('on instead take lamp:\n    say "no"\non after look:\n    say "hm"\non before give:\n    say "x"\n')
        self.assertEqual([r.noun for r in rules], ["take lamp", "look", "give"])

    def test_instead_blocks_verb(self):
        ctx, p = ctx_with('on instead take lamp:\n    say "It is bolted down."\n')
        out = registry.run_line(ctx, "take lamp")
        self.assertIn("bolted", out)
        self.assertNotIn("lamp", p.inventory)

    def test_instead_other_item_unaffected(self):
        ctx, p = ctx_with('on instead take rock:\n    say "Nope."\n')
        out = registry.run_line(ctx, "take lamp")
        self.assertNotIn("Nope", out)
        self.assertIn("lamp", p.inventory)

    def test_before_and_after_order(self):
        ctx, _ = ctx_with('on before take:\n    say "BEFORE"\non after take:\n    say "AFTER"\n')
        out = registry.run_line(ctx, "take lamp")
        self.assertLess(out.index("BEFORE"), out.index("AFTER"))
        self.assertIn("lamp", out.lower())

    def test_instead_verb_wide(self):
        ctx, p = ctx_with('on instead take:\n    say "Hands off."\n')
        self.assertIn("Hands off.", registry.run_line(ctx, "take lamp"))
        self.assertEqual(len(p.inventory), 0)

    def test_before_can_end_game(self):
        ctx, _ = ctx_with('on before take lamp:\n    end lose\n')
        out = registry.run_line(ctx, "take lamp")
        self.assertIn("lost", out)
        self.assertTrue(ctx.quit_requested)


if __name__ == "__main__":
    unittest.main()
