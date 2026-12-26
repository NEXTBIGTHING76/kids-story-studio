#!/usr/bin/env python3
"""Verify required repository files, local Markdown links, and JSON schema files."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parent
REQUIRED_FILES = (
    ".gitignore",
    ".env.example",
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    "README.md",
    "CHANGELOG.md",
    "pyproject.toml",
    "verify_repo.py",
    "docs/AI_RULES.md",
    "docs/REPO_MAP.md",
    "docs/STATE.md",
    "bibles/character_visual_dna.json",
    "bibles/character_sheet.md",
    "bibles/example_cast.md",
    "scenes/SCENE_PROMPT_TEMPLATE.md",
    "scenes/sample-page-01.json",
    "scenes/sample-page-02.json",
    "scenes/sample-page-03.json",
    "layouts/PRINT_CHECKLIST.md",
    "layouts/activity-page-template.md",
    "layouts/story-coloring-template.md",
    "schemas/character_bible.schema.json",
    "schemas/scene_prompt.schema.json",
    "validators/check_continuity.py",
    "tests/fixtures/scene-valid.json",
    "tests/fixtures/scene-drifting.json",
    "tests/test_continuity.py",
    "skills/ebook-creator/SKILL.md",
    "books/moonlit-meadow/book.json",
    "books/moonlit-meadow/the-star-in-the-meadow.epub",
    "tools/build_epub.py",
    "tests/test_epub.py",
)
MARKDOWN_LINK = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")


def main() -> int:
    errors: list[str] = []
    for relative in REQUIRED_FILES:
        if not (ROOT / relative).is_file():
            errors.append(f"missing required file: {relative}")

    for markdown in sorted(ROOT.rglob("*.md")):
        for target in MARKDOWN_LINK.findall(markdown.read_text(encoding="utf-8")):
            target = target.strip().split(maxsplit=1)[0].strip("<>")
            parsed = urlparse(target)
            if parsed.scheme or target.startswith("#"):
                continue
            local_path = unquote(parsed.path)
            if not local_path:
                continue
            resolved = (markdown.parent / local_path).resolve()
            if not resolved.exists():
                errors.append(f"broken Markdown link in {markdown.relative_to(ROOT)}: {target}")

    for relative in ("schemas/character_bible.schema.json", "schemas/scene_prompt.schema.json"):
        path = ROOT / relative
        if path.is_file():
            try:
                schema = json.loads(path.read_text(encoding="utf-8"))
                if not isinstance(schema, dict) or schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
                    errors.append(f"invalid JSON Schema declaration: {relative}")
            except (OSError, json.JSONDecodeError) as exc:
                errors.append(f"invalid schema JSON {relative}: {exc}")

    if errors:
        print("Repository verification failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"Repository verification passed ({len(REQUIRED_FILES)} required files and local Markdown links checked).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())