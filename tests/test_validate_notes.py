import unittest
from scripts.validate_notes import validate

class ValidateNotesTests(unittest.TestCase):
    def test_empty(self):
        self.assertIn("empty note", validate(""))
    def test_question_answer(self):
        self.assertEqual(validate("## Question\nWhy?\n## Answer\nBecause."), [])
    def test_unbalanced_fence(self):
        self.assertIn("unbalanced code fence", validate("Question Answer\n```python\nx=1"))
    def test_uncertainty(self):
        self.assertIn("contains outstanding work or uncertainty", validate("问题：是什么？\n回答：待核验"))

if __name__ == "__main__":
    unittest.main()
