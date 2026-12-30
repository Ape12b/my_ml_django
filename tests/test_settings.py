"""Configuration checks with standard library only; no database or server."""
import os
import runpy
import unittest
from pathlib import Path
from unittest.mock import patch

SETTINGS = Path(__file__).resolve().parents[1] / "backend/server/server/settings.py"


def load(env):
    with patch.dict(os.environ, env, clear=True):
        return runpy.run_path(str(SETTINGS))


class DevelopmentSettings(unittest.TestCase):
    def test_missing_or_blank_key(self):
        with self.assertRaises(KeyError):
            load({})
        with self.assertRaises(RuntimeError):
            load({"DJANGO_SECRET_KEY": " "})

    def test_safe_defaults(self):
        settings = load({"DJANGO_SECRET_KEY": "synthetic-test-only"})
        self.assertFalse(settings["DEBUG"])
        self.assertEqual(settings["ALLOWED_HOSTS"], ["localhost", "127.0.0.1", "[::1]"])

    def test_explicit_development(self):
        settings = load({"DJANGO_SECRET_KEY": "synthetic-test-only", "DJANGO_DEBUG": "1",
                         "DJANGO_ALLOWED_HOSTS": "localhost, example.invalid, "})
        self.assertTrue(settings["DEBUG"])
        self.assertEqual(settings["ALLOWED_HOSTS"], ["localhost", "example.invalid"])


if __name__ == "__main__":
    unittest.main()
