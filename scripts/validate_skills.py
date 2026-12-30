#!/usr/bin/env python3
"""Validate the portable skills in this repository.

Checks each skills/*/SKILL.md file for:
  * YAML frontmatter delimited by '---' lines,
  * 'name' and 'description' keys with nonempty values in that frontmatter,
  * nonempty body content after the frontmatter.

Uses only the Python standard library. Exit code is 0 when all skills
pass, 1 otherwise.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"

FRONTMATTER_RE = re.compile(r"^---[ \t]*\n(.*?)\n---[ \t]*\n?", re.DOTALL)


def parse_frontmatter(text):
    """Return (frontmatter_text, body), or (None, None) if missing/invalid."""
    match = FRONTMATTER_RE.match(text)
    if not match:
        return None, None
    return match.group(1), text[match.end():]


def parse_keys(frontmatter_text):
    """Minimal YAML-subset parser for top-level 'key: value' lines."""
    data = {}
    for line in frontmatter_text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" in line and not line.startswith((" ", "\t")):
            key, _, value = line.partition(":")
            data[key.strip()] = value.strip().strip("'\"")
    return data


def validate_skill(path):
    """Return a list of error strings for one SKILL.md path."""
    errors = []
    text = path.read_text(encoding="utf-8")
    frontmatter, body = parse_frontmatter(text)
    if frontmatter is None:
        errors.append("missing or malformed YAML frontmatter (--- block)")
        return errors
    data = parse_keys(frontmatter)
    if not data.get("name"):
        errors.append("frontmatter missing nonempty 'name'")
    if not data.get("description"):
        errors.append("frontmatter missing nonempty 'description'")
    if not body or not body.strip():
        errors.append("empty body after frontmatter")
    return errors


def iter_skill_files():
    """Return sorted list of skills/*/SKILL.md paths (empty if none)."""
    if not SKILLS_DIR.is_dir():
        return []
    return sorted(SKILLS_DIR.glob("*/SKILL.md"))


def main():
    skill_files = iter_skill_files()
    if not skill_files:
        print("No skills found in skills/*/SKILL.md")
        return 1
    failures = 0
    for path in skill_files:
        errors = validate_skill(path)
        rel = path.relative_to(REPO_ROOT)
        if errors:
            failures += 1
            print(f"FAIL {rel}")
            for err in errors:
                print(f"  - {err}")
        else:
            print(f"OK   {rel}")
    if failures:
        print(f"{failures} skill file(s) failed validation")
        return 1
    print(f"All {len(skill_files)} skill file(s) are valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
