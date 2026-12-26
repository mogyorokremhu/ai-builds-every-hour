"""Tests for the softlock analyser (task 18.3)."""
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from advent.advparser import parse_world
from advent.softlock import analyse, main

ROOT = Path(__file__).resolve().parent.parent / "worlds"

BASE = """@world
title: T
start: a
@room a
name: A
description: x
exit.east: b | door=d
@room b
name: B
description: y
exit.west: a | door=d
@item d
name: door
description: d
portable: no
locked: yes
key: k
location: a
"""


def codes(text: str) -> set[str]:
    return {p.code for p in analyse(parse_world(text)).problems}


class SoftlockTests(unittest.TestCase):
    def test_key_in_start_room_ok(self) -> None:
        self.assertEqual(codes(BASE + "@item k\nname: key\ndescription: k\nlocation: a\n"), set())

    def test_no_key_named(self) -> None:
        self.assertIn("no-key", codes(BASE.replace("key: k\n", "")))

    def test_bad_key(self) -> None:
        self.assertIn("bad-key", codes(BASE))

    def test_circular_key(self) -> None:
        c = codes(BASE + "@item k\nname: key\ndescription: k\nlocation: b\n")
        self.assertIn("circular-key", c)
        self.assertIn("room-locked-out", c)
        self.assertIn("key-unobtainable", c)

    def test_key_inside_container(self) -> None:
        text = BASE + ("@item box\nname: box\ndescription: b\nlocation: a\n"
                       "@item k\nname: key\ndescription: k\nlocation: box\n")
        self.assertEqual(codes(text), set())

    def test_chain_of_two_doors(self) -> None:
        text = BASE.replace("@item d", "@room c\nname: C\ndescription: z\nexit.west: b | door=e\n@item e\n"
                            "name: gate\ndescription: g\nportable: no\nlocked: yes\nkey: k2\nlocation: b\n@item d")
        text += "@item k\nname: key\ndescription: k\nlocation: a\n@item k2\nname: key2\ndescription: k\nlocation: b\n"
        text = text.replace("exit.west: a | door=d\n", "exit.west: a | door=d\nexit.east: c | door=e\n")
        a = analyse(parse_world(text))
        self.assertEqual(a.problems, [])
        self.assertEqual(a.rooms_reached, {"a", "b", "c"})

    def test_unobtainable_item_reported(self) -> None:
        text = BASE + "@item k\nname: key\ndescription: k\nlocation: a\n@item gem\nname: gem\ndescription: g\nlocation: nowhere_item\n"
        self.assertIn("item-unobtainable", codes(text.replace("nowhere_item", "k2") + "@item k2\nname: z\ndescription: z\nlocation: gem\n"))

    def test_real_worlds_run(self) -> None:
        for p in (ROOT / "cellar.adv", ROOT / "library" / "main.adv"):
            with redirect_stdout(io.StringIO()):
                self.assertIn(main([str(p)]), (0, 1))

    def test_cellar_clean(self) -> None:
        with redirect_stdout(io.StringIO()) as out:
            self.assertEqual(main([str(ROOT / "cellar.adv")]), 0)
        self.assertIn("0 problems", out.getvalue())

    def test_usage_and_bad_file(self) -> None:
        with redirect_stdout(io.StringIO()):
            self.assertEqual(main([]), 2)
            with tempfile.TemporaryDirectory() as d:
                f = Path(d) / "bad.adv"
                f.write_text("@room\n")
                self.assertEqual(main([str(f)]), 2)


if __name__ == "__main__":
    unittest.main()
