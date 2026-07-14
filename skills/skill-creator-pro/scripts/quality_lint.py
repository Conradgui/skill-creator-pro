#!/usr/bin/env python3
# Added by Skill Creator Pro in 2026; see the repository NOTICE.
"""Heuristic lint for skill-writing risks that require author judgment."""

import argparse
import re
from collections import defaultdict
from pathlib import Path

VAGUE_PATTERNS = {
    r"\bbe careful\b": "replace 'be careful' with the evidence or gate that proves care",
    r"\bbe thorough\b": "name the exhaustive set the agent must cover",
    r"\bbest practices\b": "name the specific practice or authoritative reference",
    r"\bas needed\b": "state the condition that makes this branch necessary",
    r"\bwhere appropriate\b": "state the decision rule for appropriateness",
    r"\bproperly\b": "replace 'properly' with an observable result",
    r"\bcorrectly\b": "replace 'correctly' with an observable result",
}

NEGATION_RE = re.compile(
    r"\b(do not|don't|never|must not|avoid)\b|不要|不得|不能|不可|禁止|绝不",
    re.IGNORECASE,
)
LOCAL_LINK_RE = re.compile(r"\[[^\]]+\]\((?![a-z]+:|#)([^)]+)\)", re.IGNORECASE)
STEP_HEADING_RE = re.compile(r"^###\s+(?:Step\s+)?\d+(?:\.|\b)", re.IGNORECASE)


def split_body(content):
    match = re.match(r"^---\r?\n.*?\r?\n---\r?\n?", content, re.DOTALL)
    return content[match.end() :] if match else content


def mask_fenced_code(lines):
    """Blank fenced-code content while preserving line positions."""
    masked = []
    fence_character = None
    for line in lines:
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
    return masked


def add_line_warning(warnings, line_number, message):
    warnings.append(f"line {line_number}: {message}")


def lint_vague_language(lines, warnings):
    for line_number, line in enumerate(lines, start=1):
        if line.lstrip().startswith("```"):
            continue
        for pattern, message in VAGUE_PATTERNS.items():
            if re.search(pattern, line, re.IGNORECASE):
                add_line_warning(warnings, line_number, message)


def lint_negation(lines, warnings):
    negative_lines = []
    for line_number, line in enumerate(lines, start=1):
        if NEGATION_RE.search(line):
            negative_lines.append(line_number)
    if negative_lines:
        shown = ", ".join(str(value) for value in negative_lines[:10])
        suffix = "..." if len(negative_lines) > 10 else ""
        warnings.append(
            f"{len(negative_lines)} hard-negative wording line(s) ({shown}{suffix}); "
            "review them as a set and keep only guardrails paired with a positive action"
        )


def lint_step_completion(lines, warnings):
    step_starts = [
        index for index, line in enumerate(lines) if STEP_HEADING_RE.match(line.strip())
    ]
    for position, start in enumerate(step_starts):
        end = step_starts[position + 1] if position + 1 < len(step_starts) else len(lines)
        block = "\n".join(lines[start:end])
        if not re.search(r"\b(done when|completion criterion)\b", block, re.IGNORECASE):
            add_line_warning(
                warnings,
                start + 1,
                "numbered step has no explicit completion criterion",
            )


def normalize_paragraph(paragraph):
    normalized = re.sub(r"[`*_#>\[\]()]", "", paragraph.lower())
    return re.sub(r"\s+", " ", normalized).strip()


def lint_duplicate_paragraphs(body, warnings):
    locations = defaultdict(list)
    offset = 1
    for paragraph in re.split(r"\n\s*\n", body):
        normalized = normalize_paragraph(paragraph)
        if len(normalized) >= 80 and not paragraph.lstrip().startswith("```"):
            locations[normalized].append(offset)
        offset += paragraph.count("\n") + 2

    for line_numbers in locations.values():
        if len(line_numbers) > 1:
            warnings.append(
                "lines "
                + ", ".join(str(value) for value in line_numbers)
                + ": repeated paragraph; keep one source of truth"
            )


def lint_context_pointers(lines, warnings):
    for index, line in enumerate(lines):
        if not LOCAL_LINK_RE.search(line):
            continue
        if re.match(r"^\s*\d+[.)]\s+", line):
            continue
        context = " ".join(lines[max(0, index - 1) : min(len(lines), index + 2)])
        if not re.search(
            r"\b(for|when|if|read|see|use)\b|详见|参见|见\s*\[|读取|当|若|用于",
            context,
            re.IGNORECASE,
        ):
            add_line_warning(
                warnings,
                index + 1,
                "local reference has no nearby condition explaining when or why to load it",
            )


def lint_script_portability(skill_path, warnings):
    scripts_dir = Path(skill_path) / "scripts"
    if not scripts_dir.exists():
        return

    affected = []
    for path in scripts_dir.rglob("*"):
        if path.suffix.lower() not in {".js", ".mjs", ".cjs"} or not path.is_file():
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            continue
        if re.search(
            r"new\s+URL\([^)]*import\.meta\.url[^)]*\)\.pathname",
            content,
            re.DOTALL,
        ):
            affected.append(str(path.relative_to(skill_path)))

    if affected:
        warnings.append(
            "Node file-URL pathname conversion is not Windows-safe in: "
            + ", ".join(affected)
            + "; use fileURLToPath(import.meta.url) before path operations"
        )


def lint_skill(skill_path):
    skill_md = Path(skill_path) / "SKILL.md"
    if not skill_md.exists():
        return ["SKILL.md not found"]

    content = skill_md.read_text(encoding="utf-8").lstrip("\ufeff")
    body = split_body(content)
    lines = mask_fenced_code(body.splitlines())
    visible_body = "\n".join(lines)
    warnings = []

    lint_vague_language(lines, warnings)
    lint_negation(lines, warnings)
    lint_step_completion(lines, warnings)
    lint_duplicate_paragraphs(visible_body, warnings)
    lint_context_pointers(lines, warnings)
    lint_script_portability(skill_path, warnings)

    if len(content.splitlines()) > 300:
        warnings.append(
            "SKILL.md exceeds 300 lines; verify that branch-specific reference is progressively disclosed"
        )

    return warnings


def main():
    parser = argparse.ArgumentParser(
        description="Report heuristic skill-writing risks without replacing author judgment.",
    )
    parser.add_argument("skill_directory")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit non-zero when any warning is found",
    )
    args = parser.parse_args()

    warnings = lint_skill(args.skill_directory)
    if warnings:
        print(f"Quality lint found {len(warnings)} warning(s):")
        for warning in warnings:
            print(f"- {warning}")
        raise SystemExit(1 if args.strict else 0)

    print("Quality lint found no heuristic warnings.")


if __name__ == "__main__":
    main()
