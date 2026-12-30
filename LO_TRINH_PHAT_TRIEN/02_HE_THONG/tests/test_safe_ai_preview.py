"""Tests for safe_ai_preview.py."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1] / "tools" / "safe_ai_preview.py"
spec = importlib.util.spec_from_file_location("safe_ai_preview", MODULE)
preview = importlib.util.module_from_spec(spec)
spec.loader.exec_module(preview)


class SafeAIPreviewTests(unittest.TestCase):
    def test_only_known_channels_are_accepted(self):
        with self.assertRaises(ValueError):
            preview.build_preview("ZZ")

    def test_preview_marks_itself_non_production(self):
        text, missing = preview.build_preview("KH")
        self.assertIn("not a production instruction", text)
        self.assertIn("Generated instructions are derived outputs", text)
        self.assertIsInstance(missing, list)

    def test_path_containment_detects_nested_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            parent = root / "managed"
            child = parent / "staging"
            child.mkdir(parents=True)
            self.assertTrue(preview.contained(child, parent))
            self.assertFalse(preview.contained(parent, child))


if __name__ == "__main__":
    unittest.main()
