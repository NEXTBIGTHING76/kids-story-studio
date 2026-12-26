# Repository map

| Path | Purpose |
| --- | --- |
| [`README.md`](../README.md) | Quick start, cross-model free-tier workflow, and source-of-truth links. |
| [`AGENTS.md`](../AGENTS.md), [`CLAUDE.md`](../CLAUDE.md), [`GEMINI.md`](../GEMINI.md) | Lean entry points to shared instructions. |
| [`docs/AI_RULES.md`](AI_RULES.md) | Canon, child-safety, privacy, and print rules. |
| [`docs/STATE.md`](STATE.md) | Current starter-kit status and validation commands. |
| [`bibles/character_visual_dna.json`](../bibles/character_visual_dna.json) | Canonical cast IDs, appearance anchors, colors, outfits, and exclusions. |
| [`bibles/character_sheet.md`](../bibles/character_sheet.md) | Human-readable locked visual sheet. |
| [`bibles/example_cast.md`](../bibles/example_cast.md) | Complete example cast context and use. |
| [`scenes/`](../scenes/SCENE_PROMPT_TEMPLATE.md) | JSON scene prompts and reusable prompt template. |
| [`layouts/PRINT_CHECKLIST.md`](../layouts/PRINT_CHECKLIST.md) | A4 and US Letter trim, safe-area, bleed, and export checklist. |
| [`layouts/activity-page-template.md`](../layouts/activity-page-template.md) | Reusable activity page brief. |
| [`layouts/story-coloring-template.md`](../layouts/story-coloring-template.md) | Reusable story-plus-coloring page brief. |
| [`schemas/character_bible.schema.json`](../schemas/character_bible.schema.json) | Character bible JSON contract. |
| [`schemas/scene_prompt.schema.json`](../schemas/scene_prompt.schema.json) | Scene prompt JSON contract. |
| [`validators/check_continuity.py`](../validators/check_continuity.py) | Checks scene character IDs, required visual anchors, and banned terms. |
| [`tests/`](../tests/test_continuity.py) | Standard-library tests and valid/drifting scene fixtures. |
| [`verify_repo.py`](../verify_repo.py) | Checks required files, local Markdown links, and schema JSON. |
| [`pyproject.toml`](../pyproject.toml) | Project metadata and test configuration. |

## Typical flow

1. Agree on canon in the bible and character sheet.
2. Draft dialogue/beats in a short ChatGPT pass; preserve IDs.
3. Ask Claude to edit for voice and continuity without changing canon.
4. Generate scene references in Gemini using the sample JSON shape and the same anchors.
5. Lay out story or activity pages, then run both verifiers and inspect print margins.