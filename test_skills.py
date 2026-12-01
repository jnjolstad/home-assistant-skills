import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent
SKILLS = ROOT / "skills"


def read_frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise AssertionError(f"{path}: no frontmatter")
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fields[k.strip()] = v.strip()
    return fields


class SkillFrontmatterTests(unittest.TestCase):
    def test_each_skill_has_valid_frontmatter(self):
        dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir())
        self.assertEqual(len(dirs), 3)
        for d in dirs:
            with self.subTest(skill=d.name):
                fm = read_frontmatter(d / "SKILL.md")
                self.assertEqual(fm.get("name"), d.name)
                desc = fm.get("description", "")
                self.assertTrue(desc.startswith("Use when"))
                self.assertLessEqual(len(desc), 1024)


if __name__ == "__main__":
    unittest.main()
