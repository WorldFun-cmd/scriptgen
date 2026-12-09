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
        for prompt in ("", "   ", "?!."):
            with self.subTest(prompt=prompt):
                with self.assertRaisesRegex(ValueError, "prompt must not be empty"):
                    generate_script(prompt, "video")

    def test_unsupported_type_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "unsupported script type"):
            generate_script("A useful topic", "article")

    def test_how_to_prompt_is_not_duplicated(self):
        for script_type in SCRIPT_TYPES:
            with self.subTest(script_type=script_type):
                script = generate_script("How to build a morning routine", script_type)
                text = " ".join([script.title, script.hook, *script.body, script.cta]).lower()
                self.assertNotIn("how to how to", text)
                self.assertNotIn("approach how to", text)
                self.assertIn("build a morning routine", text)

    def test_trailing_punctuation_is_removed(self):
        script = generate_script("How to build a morning routine?", "video")
        self.assertNotIn("?:", script.title)
        self.assertTrue(script.title.startswith("How to build a morning routine"))

    def test_plain_topic_reads_naturally(self):
        script = generate_script("Morning routines", "video")
        self.assertIn("get started with morning routines", script.hook)
        self.assertTrue(script.title.startswith("Morning routines"))


if __name__ == "__main__":
    unittest.main()
