"""Exercise structural checks against small, disposable PAS repositories."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "tools" / "validate.py"
FRONTMATTER = "---\nname: sample-skill\ndescription: Check a synthetic fixture.\n---\n"
CASE = {
    "skill": "sample-skill",
    "activation": {
        "activate": "Check this example.",
        "avoid": "Write a greeting.",
        "ambiguous": "Help with this file.",
        "overlap": "Check this example and write a summary.",
    },
    "outcome": {
        "task": "Identify the missing entry.",
        "fixture": "The index is empty.",
        "pass": ["Reports that the index is empty."],
    },
}


class ValidateTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory(prefix="PAS 审核 ")
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.skill = self.root / "skills" / "sample-skill"
        self.entry = self.write("skills/sample-skill/SKILL.md", FRONTMATTER + "# Sample\n")
        self.cases = self.write("evaluations/cases/v0.1.0.json", json.dumps([CASE]))

    def write(self, relative, content):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def validate(self, expected):
        result = subprocess.run(
            [sys.executable, "-B", str(VALIDATOR), "--root", str(self.root)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
            timeout=20,
            check=False,
        )
        self.assertEqual(result.returncode, expected, f"{result.stdout}\n{result.stderr}")
        return result

    def test_valid_links_include_encoded_spaces_unicode_and_duplicate_heading(self):
        self.entry.write_text(
            FRONTMATTER + "# Sample\n[details](references/white%20space.md#role-1)\n"
            "[unicode](<references/复核.md#示例>)\n"
            "```text\n[ignored](nonexistent.md)\n```\n",
            encoding="utf-8",
        )
        self.write("skills/sample-skill/references/white space.md", "# Role\n# Role\n")
        self.write("skills/sample-skill/references/复核.md", "# 示例\n")
        self.write("README.md", "[Sample skill][skill]\n\n[skill]: skills/sample-skill/SKILL.md\n")
        self.assertIn("passed", self.validate(0).stdout)

    def test_reports_missing_script_anchor_and_empty_resource(self):
        self.entry.write_text(
            FRONTMATTER
            + "# Sample\n[script](scripts/check.py)\n[missing heading](references/guide.md#absent)\n",
            encoding="utf-8",
        )
        self.write("skills/sample-skill/references/guide.md", "# Available\n")
        self.write("skills/sample-skill/references/empty.md", "")
        result = self.validate(1)
        for expected in ("scripts/check.py", "target does not exist", "heading fragment does not exist", "empty.md"):
            self.assertIn(expected, result.stderr)

    def test_blocks_link_outside_individually_distributed_skill(self):
        self.write("README.md", "# Repository only\n")
        self.entry.write_text(
            FRONTMATTER + "# Sample\n[outside](%2e%2e/%2e%2e/README.md)\n",
            encoding="utf-8",
        )
        self.assertIn("outside its distribution boundary", self.validate(1).stderr)

    def test_duplicate_name_and_directory_mismatch(self):
        self.write("skills/other-skill/SKILL.md", FRONTMATTER + "# Other skill\n")
        result = self.validate(1)
        self.assertIn("duplicate skill name sample-skill", result.stderr)
        self.assertIn("name must match its directory", result.stderr)

    def test_description_limit(self):
        for length, status in ((1024, 0), (1025, 1)):
            with self.subTest(length=length):
                self.entry.write_text(
                    f"---\nname: sample-skill\ndescription: {'x' * length}\n---\n# Sample\n",
                    encoding="utf-8",
                )
                result = self.validate(status)
                if status:
                    self.assertIn("description must be a nonempty string", result.stderr)

    def test_reports_duplicate_yaml_keys_and_missing_body(self):
        self.entry.write_text(
            FRONTMATTER.replace("description: ", "description: First.\ndescription: "),
            encoding="utf-8",
        )
        result = self.validate(1)
        self.assertIn("duplicate", result.stderr)
        self.assertIn("empty instruction body", result.stderr)

    def test_rejects_invalid_yaml_control_character(self):
        self.entry.write_text(FRONTMATTER.replace("fixture.", "fixture.\x00") + "# Sample\n", encoding="utf-8")
        result = self.validate(1)
        self.assertIn("invalid YAML (ReaderError)", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_requires_activation_and_outcome_evidence(self):
        self.cases.write_text(
            json.dumps([{
                "skill": "sample-skill",
                "activation": {"activate": "Use this skill."},
                "outcome": {"task": "Check.", "fixture": "Some data.", "pass": []},
            }]),
            encoding="utf-8",
        )
        result = self.validate(1)
        self.assertIn("invalid activation prompts", result.stderr)
        self.assertIn("missing outcome checks", result.stderr)

    def test_rejects_malformed_evaluation_json(self):
        self.cases.write_text("[{", encoding="utf-8")
        self.assertIn(self.cases.name, self.validate(1).stderr)


if __name__ == "__main__":
    unittest.main()
