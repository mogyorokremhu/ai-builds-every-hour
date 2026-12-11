"""Whole-package sanity: every module imports, exports resolve, docs exist, no stray TODOs."""
import importlib
import inspect
import pkgutil
import unittest
from pathlib import Path

import chatbot

PKG_DIR = Path(chatbot.__file__).parent
MODULES = [m.name for m in pkgutil.iter_modules(chatbot.__path__)]


class FullSuiteTests(unittest.TestCase):
    def test_every_module_imports_and_has_docstring(self):
        self.assertGreater(len(MODULES), 40)
        for name in MODULES:
            mod = importlib.import_module(f"chatbot.{name}")
            self.assertTrue((mod.__doc__ or "").strip(), f"chatbot.{name} lacks a docstring")

    def test_all_exports_resolve(self):
        for name in chatbot.__all__:
            self.assertTrue(hasattr(chatbot, name), name)
        self.assertEqual(len(chatbot.__all__), len(set(chatbot.__all__)))

    def test_public_classes_have_docstrings(self):
        missing = []
        for name in MODULES:
            mod = importlib.import_module(f"chatbot.{name}")
            for cname, cls in inspect.getmembers(mod, inspect.isclass):
                if cls.__module__ == mod.__name__ and not cname.startswith("_") and not cls.__doc__:
                    missing.append(f"{name}.{cname}")
        self.assertEqual(missing, [])

    def test_no_stubs_or_todos(self):
        for path in PKG_DIR.glob("*.py"):
            text = path.read_text(encoding="utf-8")
            for marker in ("TODO", "FIXME", "NotImplementedError("):
                if marker == "NotImplementedError(" and path.name in ("store.py", "gateway.py"):
                    continue  # abstract interfaces
                self.assertNotIn(marker, text, f"{path.name} contains {marker}")

    def test_every_test_file_is_discoverable(self):
        tests = Path(__file__).parent
        for path in tests.glob("test_*.py"):
            self.assertIn("unittest", path.read_text(encoding="utf-8"), path.name)


if __name__ == "__main__":
    unittest.main()
