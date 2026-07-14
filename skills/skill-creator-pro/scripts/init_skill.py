#!/usr/bin/env python3
# Modified from OpenAI's Skill Creator in 2026; see the repository NOTICE.
"""Initialize a Codex skill with a lean, behavior-first scaffold."""

import argparse
import re
import shutil
import sys
from pathlib import Path

from generate_openai_yaml import write_openai_yaml

MAX_SKILL_NAME_LENGTH = 64
ALLOWED_RESOURCES = {"scripts", "references", "assets"}

SKILL_TEMPLATE = """---
name: {skill_name}
description: [TODO: State what the skill does, then add one trigger for each distinct branch.]
---

# {skill_title}

[TODO: State the outcome and the defining constraint in one or two sentences.]

## Process

### 1. [TODO: First consequential action]

[TODO: Give the agent the non-obvious rules, source order, and authority needed for this step.]

**Done when:** [TODO: Write a checkable completion criterion.]

### 2. [TODO: Next consequential action]

[TODO: Continue only as far as this skill's behavior contract requires.]

**Done when:** [TODO: Write a checkable completion criterion.]

## Conditional reference

- For [TODO: branch or condition], read [references/example.md](references/example.md) to
  [TODO: explain why the reference is needed].

[TODO: Delete this section when no conditional reference is required. Add scripts or assets only
when they carry real reusable content.]
"""

EXAMPLE_SCRIPT = '''#!/usr/bin/env python3
"""TODO: Replace with a deterministic operation for {skill_name}, or delete."""


def main():
    raise SystemExit("Replace scripts/example.py with a real operation")


if __name__ == "__main__":
    main()
'''

EXAMPLE_REFERENCE = """# {skill_title} Branch Reference

TODO: Replace this file with branch-specific knowledge, or delete it.

Link to it from `SKILL.md` with a condition that says when and why to read it.
"""

EXAMPLE_ASSET = """TODO: Replace this placeholder with an output asset or delete it.

Assets are copied or used in outputs; they are not agent instructions.
"""


def normalize_skill_name(skill_name):
    """Normalize a skill name to lowercase hyphen-case."""
    normalized = re.sub(r"[^a-z0-9]+", "-", skill_name.strip().lower())
    return re.sub(r"-{2,}", "-", normalized.strip("-"))


def title_case_skill_name(skill_name):
    """Convert a hyphenated skill name to a display title."""
    return " ".join(word.capitalize() for word in skill_name.split("-"))


def parse_resources(raw_resources):
    if not raw_resources:
        return []

    resources = [item.strip() for item in raw_resources.split(",") if item.strip()]
    invalid = sorted(set(resources) - ALLOWED_RESOURCES)
    if invalid:
        allowed = ", ".join(sorted(ALLOWED_RESOURCES))
        print(f"[ERROR] Unknown resource type(s): {', '.join(invalid)}")
        print(f"        Allowed: {allowed}")
        raise SystemExit(1)

    return list(dict.fromkeys(resources))


def create_resource_dirs(
    skill_dir,
    skill_name,
    skill_title,
    resources,
    include_examples,
):
    for resource in resources:
        resource_dir = skill_dir / resource
        resource_dir.mkdir(exist_ok=True)

        if not include_examples:
            print(f"[OK] Created {resource}/")
            continue

        if resource == "scripts":
            path = resource_dir / "example.py"
            path.write_text(
                EXAMPLE_SCRIPT.format(skill_name=skill_name),
                encoding="utf-8",
            )
            path.chmod(0o755)
        elif resource == "references":
            path = resource_dir / "example.md"
            path.write_text(
                EXAMPLE_REFERENCE.format(skill_title=skill_title),
                encoding="utf-8",
            )
        else:
            path = resource_dir / "example-asset.txt"
            path.write_text(EXAMPLE_ASSET, encoding="utf-8")
        print(f"[OK] Created {path.relative_to(skill_dir)}")


def init_skill(
    skill_name,
    path,
    resources,
    include_examples,
    interface_overrides,
    implicit_invocation,
):
    """Create a skill directory, returning its path or None on failure."""
    skill_dir = Path(path).resolve() / skill_name
    if skill_dir.exists():
        print(f"[ERROR] Skill directory already exists: {skill_dir}")
        return None

    try:
        skill_dir.mkdir(parents=True, exist_ok=False)
        print(f"[OK] Created skill directory: {skill_dir}")

        skill_title = title_case_skill_name(skill_name)
        (skill_dir / "SKILL.md").write_text(
            SKILL_TEMPLATE.format(
                skill_name=skill_name,
                skill_title=skill_title,
            ),
            encoding="utf-8",
        )
        print("[OK] Created SKILL.md")

        result = write_openai_yaml(
            skill_dir,
            skill_name,
            interface_overrides,
            implicit_invocation,
        )
        if not result:
            shutil.rmtree(skill_dir)
            print("[INFO] Removed the incomplete skill directory.")
            return None

        create_resource_dirs(
            skill_dir,
            skill_name,
            skill_title,
            resources,
            include_examples,
        )
    except Exception as exc:
        print(f"[ERROR] Could not initialize skill: {exc}")
        if skill_dir.exists():
            shutil.rmtree(skill_dir)
            print("[INFO] Removed the incomplete skill directory.")
        return None

    print(f"\n[OK] Initialized '{skill_name}' at {skill_dir}")
    print("\nNext steps:")
    print("1. Replace every TODO and delete irrelevant scaffold sections.")
    print("2. Add and test only the resources required by the behavior contract.")
    print("3. Regenerate agents/openai.yaml after the skill body is final.")
    print("4. Run quick_validate.py and quality_lint.py.")
    print("5. Forward-test risky branches with realistic raw artifacts.")
    return skill_dir


def main():
    parser = argparse.ArgumentParser(
        description="Create a Codex skill with a behavior-first SKILL.md scaffold.",
    )
    parser.add_argument("skill_name", help="Skill name, normalized to hyphen-case")
    parser.add_argument("--path", required=True, help="Parent output directory")
    parser.add_argument(
        "--resources",
        default="",
        help="Comma-separated resource directories: scripts,references,assets",
    )
    parser.add_argument(
        "--examples",
        action="store_true",
        help="Create replace-or-delete placeholders in selected resource directories",
    )
    parser.add_argument(
        "--interface",
        action="append",
        default=[],
        help="agents/openai.yaml interface override in key=value form (repeatable)",
    )
    parser.add_argument(
        "--implicit-invocation",
        choices=("true", "false"),
        help="Whether Codex may invoke the skill implicitly; omit for product default",
    )
    args = parser.parse_args()

    skill_name = normalize_skill_name(args.skill_name)
    if not skill_name:
        print("[ERROR] Skill name must contain at least one letter or digit.")
        raise SystemExit(1)
    if len(skill_name) > MAX_SKILL_NAME_LENGTH:
        print(
            f"[ERROR] Skill name is {len(skill_name)} characters; "
            f"maximum is {MAX_SKILL_NAME_LENGTH}."
        )
        raise SystemExit(1)
    if skill_name != args.skill_name:
        print(f"[INFO] Normalized '{args.skill_name}' to '{skill_name}'.")

    resources = parse_resources(args.resources)
    if args.examples and not resources:
        print("[ERROR] --examples requires --resources.")
        raise SystemExit(1)

    implicit_invocation = (
        None
        if args.implicit_invocation is None
        else args.implicit_invocation == "true"
    )
    result = init_skill(
        skill_name,
        args.path,
        resources,
        args.examples,
        args.interface,
        implicit_invocation,
    )
    raise SystemExit(0 if result else 1)


if __name__ == "__main__":
    main()
