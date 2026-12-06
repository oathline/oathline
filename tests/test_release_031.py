"""Core 0.3.1 (Claude, Sun 6 Dec 2026, Track N0): a docs-only release so PyPI carries c024208's README (M-4: what show() does).

The code is 0.3.0's; only the version string, the CHANGELOG and the release notes change with it. PyPI shows a project's README
only from a release, so 0.3.0's page still says "renders those words itself".
"""
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(name):
    with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
        return " ".join(fh.read().split())


class Release031Test(unittest.TestCase):
    def test_changelog_says_readme_only(self):
        entry = read("CHANGELOG.md").split("## 0.3.1", 1)[1].split("## 0.3.0", 1)[0]
        self.assertIn("README only; the code is 0.3.0's.", entry)

    def test_release_notes_say_readme_only(self):
        notes = read("RELEASE_NOTES_0.3.1.md")
        self.assertIn("README only; the code is 0.3.0's.", notes)
        self.assertNotIn("renders those words itself", notes)

    def test_the_readme_is_m4s(self):
        self.assertNotIn("renders those words itself", read("README.md"))
        self.assertNotIn("Oathline renders them", read("README.md"))


if __name__ == "__main__":
    unittest.main()
