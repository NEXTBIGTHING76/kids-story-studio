# Kids Story Studio

A model-agnostic, file-first toolkit for making gentle bedtime stories and print-ready coloring/activity books while keeping characters, outfits, and illustration style consistent across short free-tier AI sessions.

## Free-tier workflow

Use each model for a bounded pass and carry the same compact source files between sessions; free-tier quotas and product behavior change, so the workflow does not depend on a specific feature or subscription.

1. **ChatGPT — dialogue and beats.** Start with the story brief and `bibles/character_visual_dna.json`. Ask for a short beat sheet and dialogue only; request character IDs with each appearance. Save accepted beats in your own project notes.
2. **Claude — editorial consistency.** Paste the beat sheet, `docs/AI_RULES.md`, and the relevant character entries. Ask for a continuity edit: preserve plot and voice, flag contradictions, and do not invent visual changes. Keep the locked traits unchanged.
3. **Gemini — multi-scene reference sheets.** Supply the same visual DNA and the prompts in `scenes/`. Generate a multi-scene reference sheet or page illustrations, one scene at a time if needed. Check each result against the locked anchors and banned drift terms before accepting it.
4. **Make pages.** Adapt `layouts/story-coloring-template.md` and `layouts/activity-page-template.md`; follow `layouts/PRINT_CHECKLIST.md` for A4 or US Letter output. Keep prompts and accepted outputs together with the project.
5. **Build an ebook.** Follow [`skills/ebook-creator/SKILL.md`](skills/ebook-creator/SKILL.md), edit the complete sample manuscript at `books/moonlit-meadow/book.json`, and run `python tools/build_epub.py books/moonlit-meadow/book.json`. The builder writes a reflowable EPUB 3 file to `exports/`.
6. **Verify continuity and ebook output.** Run `python verify_repo.py` to check repository references and schemas, then `python validators/check_continuity.py` to check the three sample scene prompts. Run `python -m unittest discover -s tests -v` for continuity and EPUB tests.

## Source of truth

- [AI rules](docs/AI_RULES.md) — single shared instruction source, linked from `AGENTS.md`, `CLAUDE.md`, and `GEMINI.md`.
- [Character visual DNA](bibles/character_visual_dna.json) — stable IDs and locked visual anchors for the complete example cast.
- [Character sheet](bibles/character_sheet.md) and [example cast notes](bibles/example_cast.md) — readable reference and story context.
- [Scene prompt template](scenes/SCENE_PROMPT_TEMPLATE.md) and [three sample page prompts](scenes/).
- [Repository map](docs/REPO_MAP.md) and [current state](docs/STATE.md).
- [Schemas](schemas/character_bible.schema.json) and [schemas](schemas/scene_prompt.schema.json).
- [Ebook creator skill](skills/ebook-creator/SKILL.md), [EPUB builder](tools/build_epub.py), [complete sample manuscript](books/moonlit-meadow/book.json), and [built sample EPUB](books/moonlit-meadow/the-star-in-the-meadow.epub).

## Project conventions

- Treat character IDs, palettes, locked traits, default outfits, and style as canon. Change them intentionally in the bible before revising scene prompts.
- Reuse the exact `anchor_keywords` in every scene prompt where that character appears. Do not paraphrase away distinctive visual details.
- Keep story text age-appropriate, reassuring, inclusive, and non-frightening; avoid unsafe instructions and real children's identifying information.
- A model output is a draft. Check text, visual continuity, licensing, and print setup before sharing or printing.
- This repository contains no model API integrations and needs only Python 3.10+ standard library for its verifiers and tests.

## Quick start

```bash
python verify_repo.py
python validators/check_continuity.py
python -m unittest discover -s tests -v
python tools/build_epub.py books/moonlit-meadow/book.json
```

See [the print checklist](layouts/PRINT_CHECKLIST.md) before exporting.