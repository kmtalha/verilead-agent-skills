#!/usr/bin/env python3
"""Validate all VeriLead SKILL.md frontmatter, line limits, and repository markdown links."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"


def main() -> None:
    errors: list[str] = []
    if not SKILLS_DIR.exists():
        print("ERROR: skills/ directory not found.", file=sys.stderr)
        sys.exit(1)

    skill_dirs = sorted(d for d in SKILLS_DIR.iterdir() if d.is_dir())
    if not skill_dirs:
        print("ERROR: No skill directories found in skills/.", file=sys.stderr)
        sys.exit(1)

    for d in skill_dirs:
        skill_md = d / "SKILL.md"
        if not skill_md.exists():
            errors.append(f"{d.name}: Missing SKILL.md")
            continue
        text = skill_md.read_text(encoding="utf-8")
        lines = text.splitlines()
        if not lines or lines[0].strip() != "---":
            errors.append(f"{d.name}: Missing opening YAML frontmatter '---'")
        if not re.search(rf"^name:\s*{re.escape(d.name)}\s*$", text, re.M):
            errors.append(f"{d.name}: Frontmatter 'name' must match folder name '{d.name}'")
        if not re.search(r"^description:", text, re.M):
            errors.append(f"{d.name}: Missing frontmatter 'description'")
        if len(lines) >= 500:
            errors.append(f"{d.name}: SKILL.md exceeds 500-line limit ({len(lines)} lines)")

        for rel in re.findall(r"\((\./[^)#]+)\)", text):
            if not (d / rel).exists():
                errors.append(f"{d.name}: Broken relative link '{rel}'")

    for doc_name in ("README.md", "llms.txt", "SKILLS_CATALOG.md"):
        doc = ROOT / doc_name
        if not doc.exists():
            continue
        text = doc.read_text(encoding="utf-8")
        for rel in re.findall(r"\((\./[^)#]+)\)", text):
            if not (ROOT / rel).exists():
                errors.append(f"{doc_name}: Broken relative link '{rel}'")

    if errors:
        print("SKILL VALIDATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        sys.exit(1)

    print(f"OK: Validated {len(skill_dirs)} skills in skills/ and all repository markdown links.")


if __name__ == "__main__":
    main()
