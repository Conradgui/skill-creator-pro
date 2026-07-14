#!/usr/bin/env python3
# Modified from OpenAI's Skill Creator in 2026; see the repository NOTICE.
"""Validate the deterministic structure and local links of a Codex skill."""

import re
import sys
from pathlib import Path

from _yaml_subset import YamlSubsetError, parse_frontmatter, parse_openai_yaml

MAX_SKILL_NAME_LENGTH = 64
MAX_SKILL_LINES = 500
ALLOWED_FRONTMATTER = {
    "name",
    "description",
    "license",
    "allowed-tools",
    "metadata",
}
GENERATED_PLACEHOLDERS = (
    "scripts/example.py",
    "references/example.md",
    "assets/example-asset.txt",
)


def mask_fenced_code(text):
    """Blank fenced-code content while preserving line positions."""
    masked = []
    fence_character = None
    for line in text.splitlines():
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if marker:
            character = marker.group(1)[0]
            if fence_character is None:
                fence_character = character
            elif character == fence_character:
                fence_character = None
            masked.append("")
            continue
        masked.append("" if fence_character is not None else line)
    return "\n".join(masked)


def parse_openai_config(path, errors):
    try:
        value = parse_openai_yaml(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, YamlSubsetError) as exc:
        errors.append(f"agents/openai.yaml is not valid supported YAML: {exc}")
        return None
    return value


def split_skill_md(skill_md, errors):
    try:
        content = skill_md.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        errors.append(f"SKILL.md is not readable UTF-8: {exc}")
        return None, None, None

    content = content.lstrip("\ufeff")
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?", content, re.DOTALL)
    if not match:
        errors.append("SKILL.md must start with valid YAML frontmatter delimited by ---")
        return content, None, None

    try:
        frontmatter = parse_frontmatter(match.group(1))
    except YamlSubsetError as exc:
        errors.append(f"SKILL.md frontmatter is invalid YAML: {exc}")
        return content, None, None

    return content, frontmatter, content[match.end() :]


def validate_frontmatter(frontmatter, errors):
    unexpected = sorted(set(frontmatter) - ALLOWED_FRONTMATTER)
    if unexpected:
        allowed = ", ".join(sorted(ALLOWED_FRONTMATTER))
        errors.append(
            f"unexpected frontmatter key(s): {', '.join(unexpected)}; allowed: {allowed}"
        )

    name = frontmatter.get("name")
    if not isinstance(name, str) or not name.strip():
        errors.append("frontmatter 'name' must be a non-empty string")
        name = ""
    else:
        name = name.strip()
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
            errors.append(
                f"name '{name}' must use lowercase letters, digits, and single hyphens"
            )
        if len(name) > MAX_SKILL_NAME_LENGTH:
            errors.append(
                f"name is {len(name)} characters; maximum is {MAX_SKILL_NAME_LENGTH}"
            )

    description = frontmatter.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append("frontmatter 'description' must be a non-empty string")
    else:
        description = description.strip()
        if "<" in description or ">" in description:
            errors.append("description cannot contain angle brackets")
        if len(description) > 1024:
            errors.append(
                f"description is {len(description)} characters; maximum is 1024"
            )

    return name


def validate_body(content, body, errors):
    if not body or not body.strip():
        errors.append("SKILL.md body is empty")
        return

    line_count = len(content.splitlines())
    if line_count > MAX_SKILL_LINES:
        errors.append(
            f"SKILL.md is {line_count} lines; keep the main file at or below "
            f"{MAX_SKILL_LINES} lines and disclose conditional reference"
        )

    todo_lines = [
        index
        for index, line in enumerate(content.splitlines(), start=1)
        if re.search(r"\[TODO\b|\bTODO:", line, re.IGNORECASE)
    ]
    if todo_lines:
        shown = ", ".join(str(line) for line in todo_lines[:8])
        suffix = "..." if len(todo_lines) > 8 else ""
        errors.append(f"unresolved TODO scaffold at line(s): {shown}{suffix}")


def validate_local_links(skill_path, body, errors):
    visible_body = mask_fenced_code(body)
    for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", visible_body):
        source_target = match.group(1).strip()
        wrapped = source_target.startswith("<") and source_target.endswith(">")
        raw_target = source_target.strip("<>")
        target = raw_target.split("#", 1)[0]
        if not target:
            continue
        if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.IGNORECASE):
            continue
        if target.startswith(("$", "{", "/")):
            continue
        if " " in target and not wrapped:
            target = target.split(" ", 1)[0]

        resolved = (skill_path / target).resolve()
        try:
            resolved.relative_to(skill_path.resolve())
        except ValueError:
            errors.append(f"local link escapes the skill folder: {raw_target}")
            continue
        if not resolved.exists():
            errors.append(f"broken local link in SKILL.md: {raw_target}")


def validate_openai_yaml(skill_path, skill_name, errors):
    config_path = skill_path / "agents" / "openai.yaml"
    if not config_path.exists():
        return
    config = parse_openai_config(config_path, errors)
    if config is None:
        return

    interface = config.get("interface")
    if not isinstance(interface, dict):
        errors.append("agents/openai.yaml must contain an 'interface' mapping")
        return

    for key in ("display_name", "short_description"):
        value = interface.get(key)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"agents/openai.yaml interface.{key} must be a non-empty string")

    short_description = interface.get("short_description")
    if isinstance(short_description, str) and not 25 <= len(short_description) <= 64:
        errors.append(
            "agents/openai.yaml interface.short_description must be 25-64 characters"
        )

    default_prompt = interface.get("default_prompt")
    if default_prompt is not None:
        if not isinstance(default_prompt, str):
            errors.append("agents/openai.yaml interface.default_prompt must be a string")
        elif skill_name and f"${skill_name}" not in default_prompt:
            errors.append(
                f"agents/openai.yaml default_prompt must mention ${skill_name}"
            )

    for icon_key in ("icon_small", "icon_large"):
        icon = interface.get(icon_key)
        if isinstance(icon, str) and icon.startswith("."):
            if not (skill_path / icon).resolve().exists():
                errors.append(f"agents/openai.yaml {icon_key} does not exist: {icon}")

    policy = config.get("policy")
    if policy is not None:
        if not isinstance(policy, dict):
            errors.append("agents/openai.yaml policy must be a mapping")
        elif not isinstance(policy.get("allow_implicit_invocation"), bool):
            errors.append("policy.allow_implicit_invocation must be true or false")


def validate_generated_placeholders(skill_path, errors):
    for relative_path in GENERATED_PLACEHOLDERS:
        path = skill_path / relative_path
        if not path.exists():
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            continue
        if re.search(r"\bTODO:\s*Replace\b|\breplace-or-delete\b", content, re.IGNORECASE):
            errors.append(f"generated placeholder has not been replaced or deleted: {relative_path}")


def validate_skill(skill_path):
    skill_path = Path(skill_path).resolve()
    errors = []
    if not skill_path.is_dir():
        return False, f"Skill directory not found: {skill_path}"

    skill_md = skill_path / "SKILL.md"
    if not skill_md.exists():
        return False, "SKILL.md not found"

    content, frontmatter, body = split_skill_md(skill_md, errors)
    skill_name = ""
    if frontmatter is not None:
        skill_name = validate_frontmatter(frontmatter, errors)
        if skill_name and skill_path.name != skill_name:
            errors.append(
                f"skill folder '{skill_path.name}' must match frontmatter name '{skill_name}'"
            )
    if content is not None and body is not None:
        validate_body(content, body, errors)
        validate_local_links(skill_path, body, errors)
    validate_openai_yaml(skill_path, skill_name, errors)
    validate_generated_placeholders(skill_path, errors)

    if errors:
        return False, "Skill validation failed:\n- " + "\n- ".join(errors)
    return True, "Skill is structurally valid."


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python quick_validate.py <skill_directory>")
        raise SystemExit(1)

    valid, message = validate_skill(sys.argv[1])
    print(message)
    raise SystemExit(0 if valid else 1)
