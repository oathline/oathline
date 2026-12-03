"""M-4 (Oathline Phase 0 audit, Thu 3 Dec 2026; OATHLINE_CLAIM_FIXES v3 5632ec9fefa4; Saroj "yes all" Fri 4 Dec 10:02).

show() takes the text FROM THE PRODUCT and refuses it unless every item of the proposal is in it (engine.py:626-658); the item words
come from the renderer the product registered. So the README must not say Oathline "renders those words itself" or "renders them".
"""
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def readme():
    with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as fh:
        return fh.read().replace("\r\n", "\n")


class ReadmeM4Test(unittest.TestCase):
    def test_the_opening_sentence(self):
        self.assertIn("Oathline binds the yes to the exact action AND to the exact words the person was shown, refuses a showing "
                      "that leaves out any item it was told must be shown, runs the action once, and writes every step to one "
                      "hash-chained log.", readme())

    def test_the_table_cell(self):
        self.assertIn("| Who writes the words the person sees | the agent or the app | nobody; the call is policed, not shown | "
                      "the application | the application, checked by Oathline: every item must be in the text; a text supplied "
                      "by the proposer is refused |", readme())

    def test_the_old_words_are_gone(self):
        for s in ("renders those words itself", "Oathline renders them"):
            self.assertNotIn(s, readme())


if __name__ == "__main__":
    unittest.main()
