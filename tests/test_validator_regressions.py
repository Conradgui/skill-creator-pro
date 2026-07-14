"""Regression tests for Skill Creator Pro validators."""

import sys
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = REPO_ROOT / "skills" / "skill-creator-pro" / "scripts"
sys.path.insert(0, str(SCRIPTS))

import quality_lint  # noqa: E402
import quick_validate  # noqa: E402
from _yaml_subset import parse_frontmatter  # noqa: E402


class ValidatorRegressionTests(unittest.TestCase):
    def test_fenced_example_link_is_not_validated(self):
        errors = []
        body = "```markdown\n[Example](MISSING.md)\n```"
        quick_validate.validate_local_links(REPO_ROOT, body, errors)
        self.assertEqual(errors, [])

    def test_real_broken_link_is_rejected(self):
        errors = []
        body = "Read [the reference](MISSING.md) when this branch is requested."
        quick_validate.validate_local_links(REPO_ROOT, body, errors)
        self.assertEqual(len(errors), 1)
        self.assertIn("broken local link", errors[0])

    def test_yaml_chomping_marker_is_supported(self):
        parsed = parse_frontmatter(
            "name: yaml-chomping\n"
            "description: >-\n"
            "  Validate a YAML chomping\n"
            "  marker fixture."
        )
        self.assertEqual(parsed["name"], "yaml-chomping")
        self.assertEqual(
            parsed["description"],
            "Validate a YAML chomping marker fixture.",
        )

    def test_quality_lint_ignores_fenced_instructions(self):
        lines = quality_lint.mask_fenced_code(
            [
                "```markdown",
                "### 1. Example only",
                "Do not read [Example](MISSING.md) as needed.",
                "```",
            ]
        )
        warnings = []
        quality_lint.lint_vague_language(lines, warnings)
        quality_lint.lint_negation(lines, warnings)
        quality_lint.lint_step_completion(lines, warnings)
        quality_lint.lint_context_pointers(lines, warnings)
        self.assertEqual(warnings, [])


if __name__ == "__main__":
    unittest.main()
