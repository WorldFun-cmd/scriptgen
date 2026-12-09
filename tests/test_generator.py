"""Tests for deterministic script generation."""

import unittest

from scriptgen.generator import SCRIPT_TYPES, generate_script


class GenerateScriptTests(unittest.TestCase):
    def test_generates_all_supported_script_types(self):
        for script_type in SCRIPT_TYPES:
            with self.subTest(script_type=script_type):
                script = generate_script("How to build a morning routine", script_type)
                self.assertTrue(script.title)
                self.assertTrue(script.hook)
                self.assertEqual(len(script.body), 3)
                self.assertTrue(script.cta)

    def test_generation_is_deterministic(self):
        first = generate_script("A useful topic", "video")
        second = generate_script("A useful topic", "video")
        self.assertEqual(first, second)

    def test_blank_prompt_is_rejected(self):
        for prompt in ("", "   "):
            with self.subTest(prompt=prompt):
                with self.assertRaisesRegex(ValueError, "prompt must not be empty"):
                    generate_script(prompt, "video")

    def test_unsupported_type_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "unsupported script type"):
            generate_script("A useful topic", "article")


if __name__ == "__main__":
    unittest.main()
