import contextlib
import io
from pathlib import Path
import tempfile
import unittest

from textstat import analyze, main


class AnalyzeTests(unittest.TestCase):
    def test_empty_text(self):
        self.assertEqual(analyze(""), {"lines": 0, "words": 0, "characters": 0, "nonempty_lines": 0})

    def test_text_with_blank_line(self):
        self.assertEqual(analyze("Hello world\n\nNext line\n"), {
            "lines": 3, "words": 4, "characters": 23, "nonempty_lines": 2
        })

    def test_json_output(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file = Path(temp_dir) / "sample.txt"
            file.write_text("One two\n", encoding="utf-8")
            stream = io.StringIO()
            with contextlib.redirect_stdout(stream):
                result = main([str(file), "--json"])
            self.assertEqual(result, 0)
            self.assertIn('"words": 2', stream.getvalue())

    def test_missing_file_returns_error(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            stream = io.StringIO()
            with contextlib.redirect_stderr(stream):
                result = main([str(Path(temp_dir) / "missing.txt")])
            self.assertEqual(result, 1)
            self.assertIn("Error reading", stream.getvalue())


if __name__ == "__main__":
    unittest.main()
