"""Tests for scriptgen command-line behaviour."""

import contextlib
import io
import os
import subprocess
import sys
import unittest
from pathlib import Path

from scriptgen.cli import main


class CliTests(unittest.TestCase):
    def test_generate_prints_structured_script(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            status = main([
                "generate",
                "--prompt",
                "How to build a morning routine",
                "--type",
                "video",
            ])

        self.assertEqual(status, 0)
        text = output.getvalue()
        self.assertIn("Title:", text)
        self.assertIn("Hook:", text)
        self.assertIn("Body:\n1.", text)
        self.assertIn("\n2.", text)
        self.assertIn("\n3.", text)
        self.assertIn("CTA:", text)

    def test_module_entry_point(self):
        project_root = Path(__file__).resolve().parents[1]
        environment = os.environ.copy()
        source = str(project_root / "src")
        environment["PYTHONPATH"] = os.pathsep.join(
            filter(None, (source, environment.get("PYTHONPATH", "")))
        )
        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "scriptgen",
                "generate",
                "--prompt",
                "A useful topic",
                "--type",
                "video",
            ],
            capture_output=True,
            text=True,
            check=False,
            env=environment,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Title:", result.stdout)
        self.assertIn("CTA:", result.stdout)

    def test_invalid_type_exits_nonzero_with_clear_error(self):
        errors = io.StringIO()
        with contextlib.redirect_stderr(errors), self.assertRaises(SystemExit) as raised:
            main(["generate", "--prompt", "A topic", "--type", "article"])

        self.assertEqual(raised.exception.code, 2)
        self.assertIn("invalid choice", errors.getvalue())

    def test_empty_prompt_exits_nonzero_with_clear_error(self):
        errors = io.StringIO()
        with contextlib.redirect_stderr(errors), self.assertRaises(SystemExit) as raised:
            main(["generate", "--prompt", "   ", "--type", "video"])

        self.assertEqual(raised.exception.code, 2)
        self.assertIn("prompt must not be empty", errors.getvalue())

    def test_missing_prompt_is_rejected(self):
        errors = io.StringIO()
        with contextlib.redirect_stderr(errors), self.assertRaises(SystemExit) as raised:
            main(["generate", "--type", "video"])

        self.assertEqual(raised.exception.code, 2)
        self.assertIn("--prompt", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
