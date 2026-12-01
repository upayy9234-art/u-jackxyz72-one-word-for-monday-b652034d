"""Local checks for the One Word for Monday entry (pure stdlib)."""

import re
import unittest
from pathlib import Path

from main import WORD


class TestWord(unittest.TestCase):
    def test_single_word_no_spaces(self):
        self.assertNotIn(" ", WORD)
        self.assertTrue(WORD.isalpha())

    def test_gate_length(self):
        self.assertGreaterEqual(len(WORD), 1)
        self.assertLessEqual(len(WORD), 20)

    def test_reads_like_a_name(self):
        self.assertTrue(re.fullmatch(r"[A-Z][a-z]+", WORD))

    def test_output_written(self):
        target = Path("/output/entry.txt")
        if target.exists():
            self.assertEqual(target.read_text(encoding="utf-8"), WORD)


if __name__ == "__main__":
    unittest.main()
