import unittest
from pathlib import Path
from molt_v6 import (
    extract_fenced_code,
    looks_like_full_replacement,
    stable_hash,
    slugify,
    candidate_from_result
)

class TestMoltV6(unittest.TestCase):

    def test_extract_fenced_code(self):
        output = "Here is some code:\n```python\ndef hello():\n    return 'world'\n```\nAnd some more text."
        expected = "def hello():\n    return 'world'"
        self.assertEqual(extract_fenced_code(output), expected)

    def test_looks_like_full_replacement(self):
        code = "def new_function():\n    pass" + ("\n# " + "a" * 120)
        target = "def old_function():\n    pass"
        self.assertTrue(looks_like_full_replacement(code, target))
        
        short_code = "pass"
        self.assertFalse(looks_like_full_replacement(short_code, target))

    def test_stable_hash(self):
        text = "hello"
        hash1 = stable_hash(text)
        hash2 = stable_hash(text)
        self.assertEqual(hash1, hash2)
        self.assertEqual(len(hash1), 64)

    def test_slugify(self):
        self.assertEqual(slugify("My Cool Task!"), "my-cool-task")
        self.assertEqual(slugify(".../unsafe/path/..."), "unsafe-path")

    def test_candidate_from_result(self):
        result = {
            "output": "```python\ndef new():\n    return 1\n" + ("\n# " + "a" * 120) + "\n```",
            "score": 0.9,
            "iteration": 1,
            "is_improvement": True
        }
        target_path = Path("dummy.py")
        target_text = "def old():\n    return 0"
        
        candidate, best_score = candidate_from_result(
            result, 0.0, target_path, target_text, 0.5
        )
        
        self.assertTrue(candidate.accepted)
        self.assertEqual(candidate.score, 0.9)
        self.assertIsNotNone(candidate.extracted_code)
        self.assertIsNotNone(candidate.diff)

if __name__ == "__main__":
    unittest.main()
