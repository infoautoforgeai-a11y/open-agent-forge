"""Unit tests for scripts/validate_skills.py (Python unittest)."""

import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import validate_skills  # noqa: E402


class FrontmatterParsingTests(unittest.TestCase):
    def test_parses_frontmatter_and_body(self):
        text = "---\nname: demo\ndescription: Does things.\n---\n\nBody here.\n"
        frontmatter, body = validate_skills.parse_frontmatter(text)
        self.assertIsNotNone(frontmatter)
        self.assertIn("name: demo", frontmatter)
        self.assertEqual(body.strip(), "Body here.")

    def test_missing_frontmatter(self):
        frontmatter, body = validate_skills.parse_frontmatter("# No frontmatter\n")
        self.assertIsNone(frontmatter)
        self.assertIsNone(body)

    def test_parse_keys(self):
        data = validate_skills.parse_keys("name: demo\ndescription: Does things.\n")
        self.assertEqual(data["name"], "demo")
        self.assertEqual(data["description"], "Does things.")


class ValidateSkillTests(unittest.TestCase):
    def _write(self, content):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        path = Path(tmp.name) / "SKILL.md"
        path.write_text(content, encoding="utf-8")
        return path

    def test_valid_skill(self):
        path = self._write(
            "---\nname: demo\ndescription: Does things.\n---\n\n# Demo\n\nBody.\n"
        )
        self.assertEqual(validate_skills.validate_skill(path), [])

    def test_missing_frontmatter_reported(self):
        path = self._write("# Demo\n\nBody.\n")
        errors = validate_skills.validate_skill(path)
        self.assertTrue(any("frontmatter" in e for e in errors))

    def test_missing_name_reported(self):
        path = self._write("---\ndescription: Does things.\n---\n\nBody.\n")
        errors = validate_skills.validate_skill(path)
        self.assertTrue(any("'name'" in e for e in errors))

    def test_missing_description_reported(self):
        path = self._write("---\nname: demo\n---\n\nBody.\n")
        errors = validate_skills.validate_skill(path)
        self.assertTrue(any("'description'" in e for e in errors))

    def test_empty_body_reported(self):
        path = self._write("---\nname: demo\ndescription: Does things.\n---\n")
        errors = validate_skills.validate_skill(path)
        self.assertTrue(any("body" in e for e in errors))


class RepoSkillsTests(unittest.TestCase):
    def test_repo_skills_pass_validation(self):
        skill_files = validate_skills.iter_skill_files()
        self.assertTrue(skill_files, "expected at least one skill in the repo")
        for path in skill_files:
            with self.subTest(skill=str(path)):
                self.assertEqual(validate_skills.validate_skill(path), [])


if __name__ == "__main__":
    unittest.main()
