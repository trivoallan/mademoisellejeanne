#!/usr/bin/env python3
"""Check that every skill follows the Agent Skills format.

https://agentskills.io/specification, read on 2027-01-01. Run by `ontrack
check` for docs/adr/local/ADR-0001.
"""

import re
import sys
from pathlib import Path

FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
FOLDERS = {"scripts", "references", "assets"}
NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
LINK = re.compile(r"\]\((?!https?://|#)([^)#\s]+)")
MAX_LINES = 500


def frontmatter(text):
    """The top-level fields. Nested lines, as under `metadata`, are skipped."""
    match = re.match(r"---\n(.*?\n)---\n", text, re.S)
    if not match:
        raise ValueError("SKILL.md does not start with a frontmatter")
    fields = {}
    for line in match[1].splitlines():
        if not line.strip() or line[0] in " #":
            continue
        key, colon, value = line.partition(":")
        value = value.strip()
        if not colon:
            raise ValueError(f"cannot read the frontmatter line: {line}")
        if value[:1] in {'"', "'"}:
            value = value[1:-1]
        elif ": " in value or " #" in value:
            raise ValueError(f"{key}: quote the value, YAML misreads ': ' and ' #'")
        fields[key] = value
    return fields


def problems(skill):
    """What breaks the format in one skill folder."""
    path = skill / "SKILL.md"
    if not path.is_file():
        return ["SKILL.md is missing"]
    text = path.read_text(encoding="utf-8")
    try:
        fields = frontmatter(text)
    except ValueError as error:
        return [str(error)]
    found = [f"unknown field: {key}" for key in sorted(fields.keys() - FIELDS)]
    name = fields.get("name", "")
    if name != skill.name or len(name) > 64 or not NAME.fullmatch(name):
        found.append(f"name must be {skill.name!r}, in lowercase letters, digits and single hyphens")
    if not 1 <= len(fields.get("description", "")) <= 1024:
        found.append("description must hold 1 to 1024 characters")
    if "compatibility" in fields and not 1 <= len(fields["compatibility"]) <= 500:
        found.append("compatibility must hold 1 to 500 characters")
    if len(text.splitlines()) > MAX_LINES:
        found.append(f"SKILL.md is over {MAX_LINES} lines: move detail to references/")
    for entry in sorted(skill.iterdir()):
        if entry.name not in FOLDERS | {"SKILL.md"}:
            found.append(f"{entry.name} belongs in references/, scripts/ or assets/")
    for link in LINK.findall(text):
        if not (skill / link).is_file():
            found.append(f"broken link: {link}")
    for sheet in sorted(skill.rglob("*.md")):
        for link in LINK.findall(sheet.read_text(encoding="utf-8")):
            # claude.ai copies each skill alone: the path to another one leads nowhere.
            if not (sheet.parent / link).resolve().is_relative_to(skill.resolve()):
                found.append(f"{sheet.name} links out of the skill: {link}. Name the other skill, and the file in it")
    return found


def main(root):
    skills = sorted(p for p in (root / "plugin" / "skills").iterdir() if p.is_dir())
    found = [f"{s.name}: {p}" for s in skills for p in problems(s)]
    print("\n".join(found) or f"{len(skills)} skills follow the format")
    return 1 if found or not skills else 0


if __name__ == "__main__":
    sys.exit(main(Path(__file__).resolve().parent.parent))
